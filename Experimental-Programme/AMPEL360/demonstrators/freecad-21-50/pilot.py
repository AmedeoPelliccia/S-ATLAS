"""S-ATLAS | DES | isolated FreeCAD tool pilot, synthetic fixture only."""
import argparse
import hashlib  # Exposed to the existing fixture pin reader.
import json
from pathlib import Path
import shutil
import tempfile
try:
    import FreeCAD as App
except ModuleNotFoundError as exc:
    if exc.name != 'FreeCAD':
        raise
    App = None

HAS_FREECAD = App is not None
if HAS_FREECAD:
    import Part
    import Sketcher
    V = App.Vector

from validator import check, inspect_document, inspect_reopened, inspect_solid, sha


ROOT = Path(__file__).resolve().parent
REV = 'DEMO-2150-CAD-01@01'
RIBS = {'A':16, 'B':44}
# Pin for this edition's source document, including its native identity.
BASE_SHA256 = '7562654708daa2a9f52cbe15ab5aab0aafd1c5148a3f0582797ae63e6f85c389'


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def build_fixture(dest):
    check(HAS_FREECAD, 'FREECAD_REQUIRED')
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


def measurements(fcstd, step, key, *, source=ROOT/'base.FCStd', source_digest=BASE_SHA256):
    identity=inspect_document(source,source_digest,fcstd,key)
    check(HAS_FREECAD,'FREECAD_REQUIRED')
    d=App.openDocument(str(fcstd))
    try:
        d.recompute()
        inspect_reopened(d,identity)
        shape=d.Support.Shape
        report=inspect_solid(shape,key)
        shape.exportStep(str(step))
        restored=Part.read(str(step))
        check(inspect_solid(restored,key)==report,'STEP_ROUND_TRIP')
        mesh=[]
        vertices,faces=shape.tessellate(0.10)
        for tri in faces:
            mesh.append([[round(t,6) for t in vertices[i]] for i in tri])
        check(sha(fcstd)==identity.output_sha256,'CHANGED_DOCUMENT')
        report.update(step_round_trip='MATCH',fcstd_sha256=identity.output_sha256,step_sha256=sha(step))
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
          destination.name==request['rib']+'.FCStd','NEW_COPY_REQUIRED')
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)/'base.FCStd'
        shutil.copyfile(baseline,work)
        before_id=inspect_document(baseline,trusted_digest,work,'base')
        check(HAS_FREECAD,'FREECAD_REQUIRED')
        d=App.openDocument(str(work))
        try:
            d.recompute()
            inspect_reopened(d,before_id)
            before=inspect_solid(d.Support.Shape,'base')
            rib=d.getObject('Rib'+request['rib'])
            check(rib.TypeId=='Part::Extrusion' and rib.Symmetric and
                  rib.LengthFwd.Value==3,'SOURCE_PARAMETER')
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
    inspect_document(baseline,trusted_digest,destination,request['rib'])
    return before


def run(out):
    check(HAS_FREECAD,'FREECAD_REQUIRED')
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
        report[key],meshes[key]=measurements(model,out/(key+'.step'),key,source=base,source_digest=ref)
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
    repo=next((x for x in ROOT.parents if (x/'.git').exists()),ROOT.parents[3])
    if target.is_relative_to(repo) or target.exists():
        parser.error('Choose a new folder outside the checkout.')
    run(target)
