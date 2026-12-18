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

    def test_epochs_and_programme_independence(self):
        text = self.nodes['APLM']['body']
        epochs = re.findall(r'^### (E[1-4]) · (.+)$', text, re.M)
        self.assertCountEqual([e for e, _ in epochs], ['E1', 'E2', 'E3', 'E4'])
        self.assertCountEqual(re.findall(r'(E[1-4])\["([^"]+)"\]', text),
                              [(e, e + ' · ' + title) for e, title in epochs])
        edges = set(diagram_edges(text))
        self.assertTrue({('E1', 'E2'), ('E2', 'E1'), ('E3', 'E4'), ('E4', 'E3')} <= edges)
        for key, node in self.nodes.items():
            with self.subTest(node=key):
                self.assertNotRegex(node['body'], r'\bLC[-_][A-Z]\b')

    def test_documentation_route_and_event_coverage(self):
        self.assertIn(['DESIGN', 'PUB', 'WD08-DOCS', 'WD08-DOCS-TEST'],
                      [route['path'] for route in self.routes])
        self.assertEqual(self.nodes['WD08-DOCS-TEST']['source'],
                         'Lifecycle-Architecture/test_documentation.py')
        for key in ('APLM', 'LDBL', 'WD08-API', 'WD08-DOCS'):
            text = self.nodes[key]['body'].lower()
            with self.subTest(key=key):
                for term in ('maintenance engineering', 'technical publications',
                             'configuration zero', 'before first flight', 'before each delivery'):
                    self.assertIn(term, text)
        first = self.nodes['APLM']['body'].split('### E1 ·', 1)[1].split('### E2 ·', 1)[0]
        self.assertIn('draft technical publications', first)
        self.assertIn('maintenance engineering', first)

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
