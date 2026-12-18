"""Fixture-specific controls for the offline viewer. Only one test needs FreeCAD."""
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import view


class MeshReview(unittest.TestCase):
    def setUp(self):
        self.meshes = json.loads((view.HERE/'meshes.json').read_bytes())
        self.results = json.loads((view.HERE/'results.json').read_bytes())

    def rebuild(self):
        with TemporaryDirectory() as tmp, patch.object(view, 'HERE', Path(tmp)):
            (view.HERE/'meshes.json').write_text(json.dumps(self.meshes), encoding='utf-8')
            (view.HERE/'results.json').write_text(json.dumps(self.results), encoding='utf-8')
            return view.build()

    def test_display_measurements_and_highlights(self):
        page = self.rebuild().decode()
        self.assertEqual(page.encode(), (view.HERE/'S-ATLAS_FreeCAD_21-50.html').read_bytes())
        decoder = json.JSONDecoder()
        meshes = decoder.raw_decode(page.split('const meshes=', 1)[1])[0]
        measures = decoder.raw_decode(page.split(', measures=', 1)[1])[0]
        self.assertEqual(meshes, self.meshes)
        for key in ('base', 'A', 'B'):
            details = measures[key]
            self.assertEqual(details['widths'], self.results[key]['width_mm'])
            self.assertLess(abs(details['faceted'] - self.results[key]['volume_mm3']), 1)
            self.assertAlmostEqual(details['faceted'] - measures['base']['faceted'],
                                   self.results[key]['delta_mm3'], places=6)
            if key == 'base':
                self.assertIsNone(details['changed'])
                self.assertEqual(details['highlight'], [])
                continue
            self.assertEqual(details['changed'], key)
            self.assertEqual(len(details['highlight']), 4)
            y = {'A': 16, 'B': 44}[key]
            for i in details['highlight']:
                for point in meshes[key][i]:
                    self.assertAlmostEqual(abs(point[1] - y), 1.35)

    def test_rebuild_refuses_swapped_meshes(self):
        self.meshes['A'], self.meshes['B'] = self.meshes['B'], self.meshes['A']
        with self.assertRaisesRegex(ValueError, 'Wrong rib'):
            self.rebuild()
        self.results['A'], self.results['B'] = self.results['B'], self.results['A']
        with self.assertRaisesRegex(ValueError, 'Wrong rib'):
            self.rebuild()

    def test_open_mesh(self):
        self.meshes['B'].pop()
        with self.assertRaisesRegex(ValueError, 'not closed'):
            self.rebuild()

    def test_wrong_volume_despite_matching_rib_widths(self):
        for tri in self.meshes['A']:
            for point in tri:
                if point[0] == 90:
                    point[0] = 91
        with self.assertRaisesRegex(ValueError, 'mesh volume'):
            self.rebuild()

    @unittest.skipUnless(importlib.util.find_spec('FreeCAD'), 'Requires FreeCAD')
    def test_rebuild_every_mesh_from_native_document(self):
        import pilot
        with TemporaryDirectory() as temp:
            for key in ('base', 'A', 'B'):
                with self.subTest(key=key):
                    model = view.HERE/(key+'.FCStd')
                    report, fresh = pilot.measurements(model, Path(temp)/(key+'.step'), key)
                    self.assertEqual(report['fcstd_sha256'], self.results[key]['fcstd_sha256'])
                    self.assertTrue(fresh == self.meshes[key], f'{key} tessellation differs from CAD')


if __name__ == '__main__':
    unittest.main()
