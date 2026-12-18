"""Document identity, protected native parameters and recorded solid checks."""
from importlib.util import find_spec
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pilot
from validator import inspect_document, inspect_reopened, sha

BASE, A, B = (pilot.ROOT / (name + '.FCStd') for name in ('base', 'A', 'B'))
REPORT = json.loads((pilot.ROOT / 'results.json').read_bytes())


def identify(model, selection):
    return inspect_document(BASE, pilot.BASE_SHA256, model, selection)


class NativeDocument(unittest.TestCase):
    def test_uid_is_shared_but_identity_is_distinct(self):
        identities = [identify(model, model.stem) for model in (BASE, A, B)]
        self.assertEqual({identity.uid for identity in identities}, {identities[0].uid})
        self.assertEqual(len({identity.output_sha256 for identity in identities}), 3)
        for identity, path in zip(identities, (BASE, A, B)):
            self.assertEqual(identity.source_sha256, pilot.BASE_SHA256)
            self.assertEqual(identity.output_sha256, REPORT[path.stem]['fcstd_sha256'])
            self.assertEqual(identity.selection, path.stem)
            step = path.with_suffix('.step')
            self.assertEqual(sha(step), REPORT[path.stem]['step_sha256'])
        with self.assertRaisesRegex(ValueError, 'DOCUMENT_LABEL'):
            identify(B, 'A')
        with self.assertRaisesRegex(ValueError, 'BASE_COPY'):
            identify(A, 'base')

    def test_native_xml_edits_are_rejected(self):
        def changed_xml(xml, path):
            root = ET.fromstring(xml)
            root.find(path).set('value', '123')
            return ET.tostring(root)

        for path, error in [
            ("Properties/Property[@name='Uid']/Uuid", 'DOCUMENT_LINEAGE'),
            ("Properties/Property[@name='Label']/String", 'DOCUMENT_LABEL'),
            ("ObjectData/Object[@name='RibA']/Properties/Property[@name='LengthFwd']/Float", 'PROTECTED_DOCUMENT'),
            ("ObjectData/Object[@name='RibB']/Properties/Property[@name='LengthFwd']/Float", 'PROTECTED_DOCUMENT'),
            ("ObjectData/Object[@name='ProfileB']/Properties/Property[@name='AttacherEngine']/Integer",
             'PROTECTED_DOCUMENT'),
        ]:
            with self.subTest(path=path):
                self.assert_rejected('Document.xml', lambda xml: changed_xml(xml, path), error)

    def test_protected_archive_members(self):
        for name in ('RibA.Shape.Map.txt', 'ProfileB.InternalShape.brp', 'Foot.Shape.brp'):
            with self.subTest(name=name):
                self.assert_rejected(name, lambda raw: raw + b'!', 'DOCUMENT_MEMBERS')

    def assert_rejected(self, name, change, error):
        with TemporaryDirectory() as temp:
            path = Path(temp) / A.name
            with ZipFile(A) as original, ZipFile(path, 'w') as altered:
                self.assertIn(name, original.namelist())
                for key in original.namelist():
                    raw = original.read(key)
                    altered.writestr(key, change(raw) if key == name else raw)
            with self.assertRaisesRegex(ValueError, error):
                identify(path, 'A')

    @unittest.skipUnless(pilot.HAS_FREECAD, 'Requires native FreeCAD for live parameter edits')
    def test_native_parameter_drift_in_memory(self):
        with TemporaryDirectory() as temp:
            model = Path(temp) / A.name
            model.write_bytes(A.read_bytes())
            identity = identify(model, 'A')
            doc = pilot.App.openDocument(str(model))
            try:
                doc.recompute()
                inspect_reopened(doc, identity)
                doc.RibB.LengthFwd = '2.70 mm'
                doc.recompute()
                with self.assertRaisesRegex(ValueError, 'RESTORED_RIB_B'):
                    inspect_reopened(doc, identity)
            finally:
                pilot.App.closeDocument(doc.Name)


@unittest.skipUnless(not pilot.HAS_FREECAD and find_spec('OCP') is not None,
                     'Optional separate OCP runtime for recorded B-rep and STEP checks')
class RecordedSolids(unittest.TestCase):
    """Check all six stored solids with a second build of the same kernel family.

    Requires the OCP Python bindings. Run in an environment without FreeCAD to
    avoid loading two conflicting sets of native libraries in one process.
    """
    @classmethod
    def setUpClass(cls):
        from OCP.BRep import BRep_Builder
        from OCP.BRepTools import BRepTools
        from OCP.IFSelect import IFSelect_RetDone
        from OCP.STEPControl import STEPControl_Reader
        from OCP.TopoDS import TopoDS_Shape

        cls.shapes = {}
        for model in (BASE, A, B):
            step = model.with_suffix('.step')
            reader = STEPControl_Reader()
            if reader.ReadFile(str(step)) != IFSelect_RetDone or not reader.TransferRoots():
                raise ValueError('STEP_READ')
            native = TopoDS_Shape()
            with ZipFile(model) as archive:
                cache = BytesIO(archive.read('Support.Shape.brp'))
            BRepTools.Read_s(native, cache, BRep_Builder())
            cls.shapes[model.stem] = (native, reader.OneShape())

    @staticmethod
    def volume(shape):
        from OCP.BRepGProp import BRepGProp
        from OCP.GProp import GProp_GProps
        props = GProp_GProps()
        BRepGProp.VolumeProperties_s(shape, props)
        return props.Mass()

    def compare(self, one, two):
        from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
        for a, b in ((one, two), (two, one)):
            diff = BRepAlgoAPI_Cut(a, b)
            self.assertTrue(diff.IsDone())
            self.assertLess(abs(self.volume(diff.Shape())), 1e-4)

    def test_step_and_native_solid_agree(self):
        from OCP.BRepCheck import BRepCheck_Analyzer
        from OCP.TopAbs import TopAbs_SOLID
        from OCP.TopExp import TopExp_Explorer
        for key, pair in self.shapes.items():
            with self.subTest(key=key):
                for shape in pair:
                    self.assertFalse(shape.IsNull())
                    self.assertTrue(BRepCheck_Analyzer(shape).IsValid())
                    solids = TopExp_Explorer(shape, TopAbs_SOLID)
                    self.assertTrue(solids.More())
                    solids.Next()
                    self.assertFalse(solids.More())
                    self.assertAlmostEqual(self.volume(shape), REPORT[key]['volume_mm3'], delta=1e-6)
                self.compare(*pair)

    def test_local_changes_equal_exact_rib_slabs(self):
        from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
        from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon
        from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
        from OCP.gp import gp_Pnt, gp_Vec

        for key, y in (('A', 16), ('B', 44)):
            for kind, original in enumerate(self.shapes['base']):
                with self.subTest(key=key, representation=kind):
                    # An independently constructed pair of 0.15 mm triangular slabs.
                    expected = original
                    for offset in (-1.5, 1.35):
                        wire = BRepBuilderAPI_MakePolygon()
                        for x, z in ((5, 5), (55, 5), (5, 40)):
                            wire.Add(gp_Pnt(x, y + offset, z))
                        wire.Close()
                        face = BRepBuilderAPI_MakeFace(wire.Wire()).Face()
                        slab = BRepPrimAPI_MakePrism(face, gp_Vec(0, 0.15, 0)).Shape()
                        cut = BRepAlgoAPI_Cut(expected, slab)
                        self.assertTrue(cut.IsDone())
                        expected = cut.Shape()
                    self.assertAlmostEqual(self.volume(original) - self.volume(expected), 262.5, delta=1e-6)
                    self.compare(expected, self.shapes[key][kind])
                    other = 'B' if key == 'A' else 'A'
                    wrong = BRepAlgoAPI_Cut(expected, self.shapes[other][kind])
                    self.assertTrue(wrong.IsDone())
                    self.assertAlmostEqual(self.volume(wrong.Shape()), 262.5, delta=1e-6)


if __name__ == '__main__':
    unittest.main()
