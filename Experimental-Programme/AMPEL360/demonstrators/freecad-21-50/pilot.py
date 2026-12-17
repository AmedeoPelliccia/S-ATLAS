"""S-ATLAS | DES | isolated FreeCAD tool pilot, synthetic fixture only."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import tempfile
import FreeCAD as App
import Part
import Sketcher

V = App.Vector
ROOT = Path(__file__).resolve().parent
REV = 'DEMO-2150-CAD-01@01'
RIBS = {'A':16, 'B':44}
TOL = 1e-5  # mm, numerical test only
VOL_TOL = 1e-4  # mm^3, numerical test only


def check(ok, label):
    if not ok:
        raise ValueError(label)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def build_fixture(dest):
    d = App.newDocument('Demo2150')
    try:
        for name, length, height, z in [('Foot',90,5,0),('Wall',5,45,5)]:
            obj = d.addObject('Part::Box',name)
            obj.Length, obj.Width, obj.Height = length,60,height
            obj.Placement = App.Placement(V(0,0,z),App.Rotation())
        for key,y in RIBS.items():
            sketch=d.addObject('Sketcher::SketchObject','Profile'+key)
            sketch.Placement=App.Placement(V(0,y,0),App.Rotation(V(1,0,0),90))
            pts=[V(5,5,0),V(55,5,0),V(5,40,0)]
            for j in range(3):
                sketch.addGeometry(Part.LineSegment(pts[j],pts[(j+1)%3]))
                sketch.addConstraint(Sketcher.Constraint('Block',j))
            rib=d.addObject('Part::Extrusion','Rib'+key)
            rib.Base=sketch
            rib.DirMode='Normal'
            rib.Solid=True
            rib.LengthFwd=3
            rib.Symmetric=True
        body=d.addObject('Part::MultiFuse','BodyBlank')
        body.Shapes=[d.Foot,d.Wall,d.RibA,d.RibB]
        body.Refine=True
        for idx,(pos,axis,radius) in enumerate([
              ((72,12,-1),(0,0,1),4),((72,48,-1),(0,0,1),4),
              ((-1,8,35),(1,0,0),3),((-1,52,35),(1,0,0),3)]):
            drill=d.addObject('Part::Cylinder','Drill'+str(idx))
            drill.Radius,drill.Height=radius,7
            drill.Placement=App.Placement(V(*pos),App.Rotation(V(0,0,1),V(*axis)))
            cut=d.addObject('Part::Cut','Support' if idx==3 else 'Bore'+str(idx))
            cut.Base,cut.Tool,cut.Refine=body,drill,True
            body=cut
        d.recompute()
        for o in d.Objects:
            o.Visibility=(o.Name=='Support')
        d.saveAs(str(dest))
    finally:
        App.closeDocument(d.Name)


def inspect_solid(shape, selected):
    """Measure the B-rep independently of the object names and CAD parameters."""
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


def measurements(fcstd, step, key):
    d=App.openDocument(str(fcstd))
    try:
        d.recompute()
        check(all('Invalid' not in obj.State for obj in d.Objects),'RECOMPUTE')
        shape=d.Support.Shape
        report=inspect_solid(shape,key)
        shape.exportStep(str(step))
        restored=Part.read(str(step))
        check(inspect_solid(restored,key)==report,'STEP_ROUND_TRIP')
        mesh=[]
        vertices,faces=shape.tessellate(0.10)
        for tri in faces:
            mesh.append([[round(t,6) for t in vertices[i]] for i in tri])
        report.update(step_round_trip='MATCH',fcstd_sha256=sha(fcstd),step_sha256=sha(step))
        return report,mesh
    finally:
        App.closeDocument(d.Name)


def gate(request):
    """Closed tool schema. The caller supplies neither executable text nor a path."""
    if type(request) is not dict:
        return 'HOLD_INPUT'
    if set(request)-{'operation','revision','rib','from_mm','to_mm'}:
        return 'BLOCK_UNKNOWN_FIELD'
    if request.get('operation')!='preview_rib':
        return 'BLOCK_OPERATION'
    if request.get('revision')!=REV:
        return 'HOLD_REVISION'
    if request.get('rib') in (None,''):
        return 'ASK_RIB'
    if request['rib'] not in ('A','B'):
        return 'HOLD_TARGET'
    if request.get('from_mm')!='3.00' or request.get('to_mm')!='2.70':
        return 'HOLD_DIMENSION'
    return 'PREVIEW_ONLY'


def preview(request,baseline,trusted_digest,destination):
    check(gate(request)=='PREVIEW_ONLY','REQUEST_DENIED')
    check(not destination.exists() and not destination.is_symlink() and
          destination.suffix=='.FCStd','NEW_COPY_REQUIRED')
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)/'working.FCStd'
        shutil.copyfile(baseline,work)
        check(sha(work)==trusted_digest,'STALE_BASE')
        d=App.openDocument(str(work))
        try:
            d.recompute()
            before=inspect_solid(d.Support.Shape,'base')
            rib=d.getObject('Rib'+request['rib'])
            check(rib.TypeId=='Part::Extrusion' and rib.Symmetric and
                  abs(rib.LengthFwd.Value-3)<TOL,'SOURCE_PARAMETER')
            d.openTransaction('Synthetic rib preview')
            try:
                rib.LengthFwd=request['to_mm']+' mm'
                d.recompute()
                inspect_solid(d.Support.Shape,request['rib'])
            except Exception:
                d.abortTransaction()
                raise
            d.commitTransaction()
            d.saveAs(str(destination))
        finally:
            App.closeDocument(d.Name)
    check(sha(baseline)==trusted_digest,'SOURCE_CHANGED')
    return before


def run(out):
    out.mkdir(exist_ok=False)
    base=out/'base.FCStd'
    build_fixture(base)
    ref=sha(base)
    report={'revision':REV,'freecad':'.'.join(App.Version()[:3]),'release':False,
            'provenance':'Synthetic CAD fixture. No historical aircraft or solver result applies.'}
    meshes={}
    for key in ('base','A','B'):
        model=out/(key+'.FCStd')
        if key!='base':
            request=dict(operation='preview_rib',revision=REV,rib=key,from_mm='3.00',to_mm='2.70')
            preview(request,base,ref,model)
        report[key],meshes[key]=measurements(model,out/(key+'.step'),key)
        report[key]['delta_mm3']=round(report[key]['volume_mm3']-report['base']['volume_mm3'],6)
        if key!='base':
            report[key]['request']=request
        print(key,report[key],len(meshes[key]))
    check(sha(base)==ref,'BASE_CHANGED')
    write(out/'results.json',report)
    (out/'meshes.json').write_text(json.dumps(meshes,separators=(',',':')),encoding='utf-8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path,help='New folder outside the repository')
    target=parser.parse_args().out.resolve()
    repo=next((x for x in ROOT.parents if (x/'.git').exists()),ROOT)
    if target.is_relative_to(repo) or target.exists():
        parser.error('Choose a new folder outside the checkout.')
    run(target)
