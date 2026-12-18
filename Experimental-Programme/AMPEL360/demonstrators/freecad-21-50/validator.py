"""Independent checks for one synthetic support, with optional FreeCAD kernel checks."""
from datetime import datetime
import hashlib
from io import BytesIO
import math
from typing import NamedTuple
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile


RIBS = {'A':16, 'B':44}
TOL = 1e-5  # mm, numerical test only
VOL_TOL = 1e-4  # mm^3, numerical test only


def check(ok, label):
    if not ok:
        raise ValueError(label)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class DocumentIdentity(NamedTuple):
    """The shared native UUID indicates lineage. It cannot distinguish previews."""
    source_sha256: str
    selection: str
    output_sha256: str
    uid: str


def _xml(data):
    try:
        with ZipFile(BytesIO(data)) as archive:
            names = archive.namelist()
            check(len(names) == len(set(names)), 'DUPLICATE_MEMBER')
            # Recomputed solid caches can change during save. Preserve the other
            # members byte for byte, including all shape maps and sketch caches.
            rebuilt = {'RibA', 'RibB', 'BodyBlank', 'Support', 'Bore0', 'Bore1', 'Bore2',
                       'Drill0', 'Drill1', 'Drill2', 'Drill3'}
            changing = {key + '.Shape.brp' for key in rebuilt} | {'Document.xml'}
            members = {name: None if name in changing else archive.read(name) for name in names}
            return ET.fromstring(archive.read('Document.xml')), members
    except (KeyError, BadZipFile, ET.ParseError) as exc:
        raise ValueError('DOCUMENT_ARCHIVE') from exc


def _single(root, path):
    nodes = root.findall(path)
    check(len(nodes) == 1, 'DOCUMENT_STRUCTURE')
    return nodes[0]


def inspect_document(source, digest, candidate, selected):
    """Compare complete native XML with the pinned source for this FreeCAD 1.0 fixture.

    Transform only the expected source tree. No property or subtree of the candidate
    is dropped. B-rep data outside Document.xml is checked geometrically on reopen.
    """
    original = source.read_bytes()
    check(hashlib.sha256(original).hexdigest() == digest, 'STALE_BASE')
    check(selected in ('base', 'A', 'B'), 'UNKNOWN_TARGET')
    expected, members = _xml(original)
    uid = _single(expected, "Properties/Property[@name='Uid']/Uuid").get('value')
    label = _single(expected, "Properties/Property[@name='Label']/String")
    check(uid and label.get('value') == 'base', 'BASE_IDENTITY')
    output = candidate.read_bytes()
    identity = DocumentIdentity(digest, selected, hashlib.sha256(output).hexdigest(), uid)
    if selected == 'base':
        check(identity.output_sha256 == digest, 'BASE_COPY')
        return identity

    actual, candidate_members = _xml(output)
    check(members == candidate_members, 'DOCUMENT_MEMBERS')
    check(_single(actual, "Properties/Property[@name='Uid']/Uuid").get('value') == uid,
          'DOCUMENT_LINEAGE')
    check(_single(actual, "Properties/Property[@name='Label']/String").get('value') == selected,
          'DOCUMENT_LABEL')
    label.set('value', selected)
    stamp = "Properties/Property[@name='LastModifiedDate']/String"
    date = _single(actual, stamp).get('value', '')
    datetime.strptime(date, '%Y-%m-%dT%H:%M:%SZ')
    _single(expected, stamp).set('value', date)

    # Narrow serialisation deltas observed in this headless FreeCAD 1.0 fixture.
    for prop in ('Material', 'Meta'):
        _single(expected, f"Properties/Property[@name='{prop}']").set('status', '1')
    for key in RIBS:
        path = (f"ObjectData/Object[@name='Profile{key}']/Properties/"
                "Property[@name='AttacherEngine']/Integer")
        check(_single(expected, path).get('value') == '0', 'BASE_ATTACHMENT')
        _single(expected, path).set('value', '1')
    visibility = expected.findall("ObjectData/Object/Properties/Property[@name='Visibility']")
    check(len(visibility) == 15, 'FEATURE_COUNT')
    for field in visibility:
        check(field.get('status') == '649', 'BASE_VISIBILITY')
        field.set('status', '648')

    depth = _single(expected, f"ObjectData/Object[@name='Rib{selected}']/Properties/"
                              "Property[@name='LengthFwd']/Float")
    check(depth.get('value') == '3.0000000000000000', 'BASE_PARAMETER')
    depth.set('value', format(2.7, '.16f'))
    check(ET.tostring(expected) == ET.tostring(actual), 'PROTECTED_DOCUMENT')
    return identity


def inspect_reopened(document, identity):
    """Recheck interpreted links and values, including the attachment mode on restore."""
    check(document.Uid == identity.uid and document.Label == identity.selection, 'RESTORED_IDENTITY')
    check(len(document.Objects) == 15 and
          all('Invalid' not in obj.State for obj in document.Objects), 'RECOMPUTE')
    for key in RIBS:
        sketch = document.getObject('Profile' + key)
        rib = document.getObject('Rib' + key)
        check(sketch is not None and sketch.TypeId == 'Sketcher::SketchObject' and
              sketch.FullyConstrained and sketch.AttacherEngine == 'Engine Plane', 'RESTORED_SKETCH')
        check(rib is not None and rib.TypeId == 'Part::Extrusion' and rib.Base == sketch and
              rib.Symmetric and rib.Solid and rib.DirMode == 'Normal' and
              rib.LengthFwd.Value == (2.7 if key == identity.selection else 3.0),
              'RESTORED_RIB_' + key)


def inspect_solid(shape, selected):
    """Measure the B-rep independently of the object names and CAD parameters."""
    import FreeCAD as App
    import Part
    V = App.Vector
    check(selected in ('base', 'A', 'B'), 'UNKNOWN_TARGET')
    check(not shape.isNull() and shape.isValid() and len(shape.Solids)==1,'INVALID_SOLID')
    box=shape.BoundBox
    bounds=(box.XMin,box.YMin,box.ZMin,box.XMax,box.YMax,box.ZMax)
    check(all(abs(x-y)<TOL for x,y in zip(bounds,(0,0,0,90,60,50))),'ENVELOPE')
    # Test the cylindrical faces, not a feature ID or only their count.
    expected=[(72,12,2.5,4,0,0,1),(72,48,2.5,4,0,0,1),
              (2.5,8,35,3,1,0,0),(2.5,52,35,3,1,0,0)]
    holes=[]
    for f in shape.Faces:
        if isinstance(f.Surface,Part.Cylinder):
            a=f.Surface.Axis
            x,y,z=f.CenterOfMass
            holes.append((x,y,z,f.Surface.Radius,abs(a.x),abs(a.y),abs(a.z)))
            check(abs(f.Area-2*math.pi*f.Surface.Radius*5)<TOL,'BORE_AREA')
    check(len(holes)==4 and all(any(all(abs(i-j)<TOL for i,j in zip(h,e))
          for h in holes) for e in expected),'INTERFACE')
    # Compare both mounting plates, including their holes, by solid difference.
    for block,axis,centres,rad in [
        (Part.makeBox(90,60,5),V(0,0,1),[V(72,y,-1) for y in (12,48)],4),
        (Part.makeBox(5,60,50),V(1,0,0),[V(-1,y,35) for y in (8,52)],3)]:
        expected_plate=block
        for center in centres:
            expected_plate=expected_plate.cut(Part.makeCylinder(rad,7,center,axis))
        measured=shape.common(block)
        check(abs(expected_plate.cut(measured).Volume)+abs(measured.cut(expected_plate).Volume)
              <VOL_TOL,'MOUNTING_PLATES')
    widths={}
    for key,y in RIBS.items():
        w=2.7 if key==selected else 3.0
        region=shape.common(Part.makeBox(85,10,45,V(5,y-5,5)))
        verts=[V(5,y-w/2,5), V(55,y-w/2,5), V(5,y-w/2,40)]
        ref=Part.Face(Part.makePolygon(verts+[verts[0]])).extrude(V(0,w,0))
        check(abs(ref.cut(region).Volume)+abs(region.cut(ref).Volume)<VOL_TOL,'RIB_'+key)
        widths[key]=round(region.BoundBox.YLength,6)
    vol=90*60*5+5*60*45-5*math.pi*(2*4**2+2*3**2)+875*(6.0 if selected=='base' else 5.7)
    check(abs(shape.Volume-vol)<VOL_TOL,'VOLUME')
    return dict(volume_mm3=round(shape.Volume,6),width_mm=widths,bores=4,
                mounting_plates='MATCH',solid='VALID')
