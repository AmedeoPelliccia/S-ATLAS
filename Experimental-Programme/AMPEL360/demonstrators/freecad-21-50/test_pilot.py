"""Regression cases for the synthetic fixture. No configuration is released."""
import json
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
import examples
import view
from skill import dispatch, fixture_pin, p, unique


class Pilot(unittest.TestCase):
    def setUp(self):
        self.args=dict(revision=p.REV,rib='A',from_mm='3.00',to_mm='2.70')
        self.pin=fixture_pin()

    @unittest.skipUnless(p.HAS_FREECAD, 'Requires native FreeCAD')
    def test_baseline_and_both_previews(self):
        for k in ('A','B'):
            result=dispatch('preview_rib',dict(self.args,rib=k),k,self.pin)
            self.assertEqual(result['state'],'PREVIEW_ONLY')
            self.assertEqual(result['delta_volume'],{'value':'-262.500000','unit':'mm3'})
            self.assertEqual(result['widths'][k],{'value':'2.70','unit':'mm'})
            self.assertFalse(result['release'])
        self.assertEqual(p.sha(p.ROOT/'base.FCStd'),self.pin)

    @unittest.skipUnless(p.HAS_FREECAD, 'Requires native FreeCAD')
    def test_wrong_rib_same_volume(self):
        a,b=[p.Part.read(str(p.ROOT/(k+'.step'))) for k in ('A','B')]
        self.assertAlmostEqual(a.Volume,b.Volume,places=5)
        with self.assertRaisesRegex(ValueError,'RIB_A'):
            p.inspect_solid(b,'A')

    def test_no_host_selection(self):
        self.assertEqual(dispatch('preview_rib',self.args,None,self.pin)['state'],'ASK_RIB')

    def test_selection_disagrees(self):
        self.assertEqual(dispatch('preview_rib',self.args,'B',self.pin)['state'],'HOLD_SELECTION_MISMATCH')

    def test_changed_source(self):
        self.assertEqual(dispatch('preview_rib',self.args,'A','0'*64),
                         {'state':'HOLD_TOOL','reason':'STALE_BASE'})

    def test_revision(self):
        self.assertEqual(dispatch('preview_rib',dict(self.args,revision='02'),'A',self.pin)['state'],'HOLD_REVISION')

    def test_wrong_dimension(self):
        for value in (2.70,'2.40',None,'2.7 cm'):
            self.assertEqual(dispatch('preview_rib',dict(self.args,to_mm=value),'A',self.pin)['state'],'HOLD_DIMENSION')

    def test_unsupported_operation(self):
        self.assertEqual(dispatch('release',self.args,'A',self.pin)['state'],'BLOCK_OPERATION')

    def test_unknown_field(self):
        self.assertEqual(dispatch('preview_rib',dict(self.args,path='arbitrary'),'A',self.pin)['state'],'BLOCK_UNKNOWN_FIELD')

    def test_duplicate_key(self):
        with self.assertRaisesRegex(ValueError,'DUPLICATE_KEY'):
            json.loads('{"rib":"B","rib":"A"}',object_pairs_hook=unique)

    @unittest.skipUnless(p.HAS_FREECAD, 'Requires native FreeCAD')
    def test_examples(self):
        examples.verify()

    def test_unavailable_runtime_cannot_grant_preview(self):
        from unittest.mock import patch
        with patch.object(p, 'HAS_FREECAD', False):
            result=dispatch('preview_rib', self.args, 'A', self.pin)
            self.assertEqual(result, {'state':'HOLD_TOOL','reason':'FREECAD_UNAVAILABLE'})

    def test_dialogue_records(self):
        examples.verify(recorded=True)

    def test_view(self):
        self.assertEqual((p.ROOT/'S-ATLAS_FreeCAD_21-50.html').read_bytes(),view.build())

    @unittest.skipUnless(p.HAS_FREECAD, 'Requires native FreeCAD')
    def test_recorded_models(self):
        report=json.loads((p.ROOT/'results.json').read_bytes())
        self.assertFalse(report['release'])
        self.assertEqual(report['revision'],p.REV)
        with TemporaryDirectory() as tmp:
            for k in ('base','A','B'):
                with self.subTest(rib=k):
                    model,step=(p.ROOT/(k+ext) for ext in ('.FCStd','.step'))
                    self.assertEqual(p.sha(model),report[k]['fcstd_sha256'])
                    self.assertEqual(p.sha(step),report[k]['step_sha256'])
                    result,_=p.measurements(model,Path(tmp)/(k+'.step'),k)
                    geometry=p.inspect_solid(p.Part.read(str(step)),k)
                    for key,value in geometry.items():
                        self.assertEqual(value,result[key])
                        self.assertEqual(value,report[k][key])
                    self.assertEqual(result['step_round_trip'],report[k]['step_round_trip'])
                    delta=result['volume_mm3']-report['base']['volume_mm3']
                    self.assertAlmostEqual(delta,report[k]['delta_mm3'],places=6)

    @unittest.skipUnless(p.HAS_FREECAD, 'Requires native FreeCAD')
    def test_wrong_bore(self):
        a=p.Part.read(str(p.ROOT/'A.step'))
        a=a.cut(p.Part.makeCylinder(4.5,7,p.V(72,12,-1)))
        with self.assertRaisesRegex(ValueError,'INTERFACE'):
            p.inspect_solid(a,'A')


if __name__=='__main__':
    unittest.main()
