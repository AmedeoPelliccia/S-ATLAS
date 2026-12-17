"""Regression checks for the two reference articles. No programme profile required."""
import re
import unittest

from build import BASE, build
from verify import check_article_coverage


ARTICLES = {
    'APLM': 'Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md',
    'LDBL': 'Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md',
}


def diagram_edges(text):
    """Read the directed edges in the reader's simple Mermaid subset."""
    for line in text.splitlines():
        if '-->' in line:
            line = re.sub(r'\["[^"]+"\]', '', line.strip())
            source, target = re.split(r'\s*-->(?:\|[^|]*\|)?\s*', line)
            yield source, target


class LifecycleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.nodes, cls.edges, cls.routes = build()

    def test_articles_on_guided_route(self):
        for key, path in ARTICLES.items():
            self.assertEqual(self.nodes[key]['source'], path)
            self.assertEqual(self.nodes[key]['uri'], 'core/' + key)
            self.assertTrue(self.nodes[key]['article'])
            self.assertIn(path, self.nodes['GUIDE']['body'])
        self.assertIn(['THREAD', 'APLM', 'LDBL', 'CSDB'], [r['path'] for r in self.routes])
        targets = {e['to'] for e in self.edges if e['from'] == 'LDBL'}
        self.assertTrue({'SSOT', 'CLDB', 'CSDB'} <= targets)

    def test_unregistered_source_fails_even_if_graph_omits_it(self):
        check_article_coverage(BASE, self.nodes)
        for key in ARTICLES:
            incomplete = self.nodes.copy()
            del incomplete[key]
            with self.assertRaisesRegex(ValueError, 'unregistered core articles: .*' + key):
                check_article_coverage(BASE, incomplete)

    def test_stage_register_and_decisions_match_diagram(self):
        text = self.nodes['APLM']['body']
        headings = re.findall(r'^### (LC-[A-Q] · .+)$', text, re.M)
        self.assertCountEqual([h[3] for h in headings], list('ABCDEFGHIJKLMNOPQ'))
        vertices = re.findall(r'\b(\w+)\["(LC-[A-Q] · [^"]+)"\]', text)
        self.assertCountEqual(vertices, [(h[3], h) for h in headings])
        transitions = re.findall(r'^\| LC-([A-Q]) → LC-([A-Q]) \|', text, re.M)
        edges = list(diagram_edges(text))
        self.assertCountEqual(edges, transitions)
        self.assertTrue({('F', 'G'), ('G', 'H'), ('M', 'J')} <= set(edges))
        self.assertNotIn(('F', 'H'), edges)
        self.assertEqual({b for a, b in edges if a == 'N'}, {'M'})

    def test_catalogue_and_publication_inputs(self):
        text = self.nodes['LDBL']['body']
        domains = re.findall(r'^### (1\.[1-5] .+)$', text, re.M)
        self.assertCountEqual([d[:3] for d in domains], ['1.1', '1.2', '1.3', '1.4', '1.5'])
        self.assertCountEqual(domains, re.findall(r'\["(1\.[1-5] [^"]+)"\]', text))
        edges = set(diagram_edges(text))
        self.assertTrue({('DESIGN', 'CSDB'), ('BUILD', 'CSDB'), ('CLDB', 'AGES')} <= edges)
        self.assertFalse(any(a == 'CLDB' and b in {'DESIGN', 'BUILD', 'CSDB'} for a, b in edges))


if __name__ == '__main__':
    unittest.main()
