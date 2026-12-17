"""Read-only comparison of projection, portable HTML and original source bytes."""
import argparse
import base64
import collections
import gzip
import json
from pathlib import Path
import sys
sys.dont_write_bytecode=True
from build import BASE, ROOT, build, check, nodepath


def check_article_coverage(base, core):
    """Discover authored sources independently of the graph and its output files."""
    expected = {'navigation/CONTRACT.md'}
    for path in base.rglob('*.md'):
        relative = path.relative_to(base)
        if relative.parts[0] != 'navigation':
            expected.add(relative.as_posix())
    counts = collections.Counter(n['source'] for n in core.values() if n['type'] == 'doc')
    missing = expected.difference(counts)
    duplicates = sorted(path for path, count in counts.items() if count > 1)
    check(not missing, 'unregistered core articles: ' + ', '.join(sorted(missing)))
    check(not duplicates, 'duplicate core articles: ' + ', '.join(duplicates))


def verify(profile, viewer):
    _, core, internal, tours = build()
    check_article_coverage(BASE, core)
    roots, nodes, edges, routes = build(profile)
    check(all(nodes.get(i) == n for i, n in core.items()), 'profile changed a core node')
    inside = [e for e in edges if e['from'] in core and e['to'] in core]
    check(inside == internal, 'profile changed core links')
    check([t for t in routes if t['space']=='core'] == tours, 'core routes changed')
    totals = collections.Counter()
    for key, base in roots.items():
        doc = json.loads((base/'navigation/graph.json').read_text('utf-8'))
        rows = [n for n in nodes.values() if n['space']==key]
        expected = [{k:v for k,v in n.items() if k not in ('path','body')} for n in rows]
        check(doc['nodes']==expected, 'stale node list in '+key)
        typed = [dict(source=nodes[e['from']]['uri'],predicate=e['label'],target=nodes[e['to']]['uri'])
                 for e in edges if (e in internal)==(key=='core')]
        check(doc['edges']==typed, 'stale edge list in '+key)
        check(doc['routes']==[r for r in routes if r['space']==key], 'stale routes in '+key)
        for n in rows:
            card = nodepath(n,roots).read_text('utf-8')
            check(n['uri'] in card and n['title'] in card, 'missing card '+n['uri'])
            totals[n['type']]+=1
    count=None
    if viewer:
        raw = viewer.read_text('utf-8').split('const data=',1)[1]
        data = json.JSONDecoder().raw_decode(raw)[0]
        check(data['edges']==edges and data['routes']==routes,'HTML routes or edges changed')
        check([{k:v for k,v in n.items() if k!='html'} for n in data['nodes']]==
              [{k:v for k,v in n.items() if k!='body'} for n in nodes.values()], 'HTML metadata mismatch')
        check(all(n['path'] in data['files'] and n['html'] for n in data['nodes']), 'missing node content')
        for n in data['nodes']:
            if 'registerPath' in n:
                check(n['registerPath'] in data['files'], 'missing register for '+n['uri'])
            if n['space']=='core' and n.get('article'):
                check('class="mermaid"' not in n['html'], 'unrendered diagram in '+n['path'])
        for path, compressed in data['files'].items():
            f=(ROOT/path).resolve()
            check(any(f.is_relative_to(b) for b in roots.values()),'file outside selected namespaces')
            check(gzip.decompress(base64.b64decode(compressed,validate=True))==f.read_bytes(),
                  'source bytes differ for '+path)
        count=len(data['files'])
    return dict(result='PASS',nodes=len(nodes),core_nodes=len(core),edges=len(edges),
                core_edges=len(internal),routes=len(routes),embedded_files=count,by_type=totals)

if __name__=='__main__':
    command=argparse.ArgumentParser(description=__doc__)
    command.add_argument('--profile',type=Path,help='Optional trusted programme profile directory')
    command.add_argument('--html',type=Path,help='Check the corresponding offline reader')
    args=command.parse_args()
    print(json.dumps(verify(args.profile,args.html),indent=2,ensure_ascii=False))
