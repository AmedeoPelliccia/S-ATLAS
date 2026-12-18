"""Build the programme-independent graph and optionally attach a scoped implementation.
Use Python 3.10+ and Pandoc (only for HTML). No network service is required.
"""
import base64,collections,html,importlib.util,json,os,re,subprocess,sys,argparse,gzip,shutil
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
BASE=HERE.parent
ROOT=BASE.parent
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    b=s.encode('utf-8')
    if not p.exists() or p.read_bytes()!=b:p.write_bytes(b)
def rel(p,q):
    return Path(os.path.relpath(q,p.parent)).as_posix()
def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False)
def check(test,msg):
    if not test:raise ValueError(msg)
def nodepath(n,roots):return roots[n['space']]/'navigation'/'nodes'/n['type']/(n['id']+'.md')
def build(profile=None):
    raw=json.loads((HERE/'core.json').read_text('utf-8'))
    roots={'core':BASE}
    nodes={};edges=[];routes=[]
    def register(key,items,links,tours):
        for x in items:
            i=x['id']
            check(i not in nodes and re.fullmatch(r'[A-Za-z0-9._-]+',i) and i not in ('.','..'),'duplicate or invalid ID '+i)
            check(re.fullmatch(r'[a-z0-9-]+',x['type']),'type '+i)
            p=(roots[key]/x['source']).resolve()
            check(p.is_relative_to(roots[key]) and p.is_file(),'unresolved source '+str(p))
            if 'registerPath' in x:
                register_file=(roots[key]/x['registerPath']).resolve()
                check(register_file.is_relative_to(roots[key]) and register_file.is_file()
                      and register_file.suffix=='.html','unresolved register for '+i)
                x['registerPath']=register_file.relative_to(ROOT).as_posix()
            x.update(space=key,uri=key+'/'+i,path=p.relative_to(ROOT).as_posix())
            nodes[i]=x
        for e in links:
            a,b=e['from'],e['to']
            check(a in nodes and b in nodes and a!=b and e['label'].strip(),'broken relation '+str(e))
            check(nodes[a]['space']==key or nodes[b]['space']==key,'profile rewriting core '+str(e))
            if e not in edges:edges.append(e)
        for t in tours:
            for a,b in zip(t[1:],t[2:]):
                check(any({e['from'],e['to']}=={a,b} for e in edges),'unconnected route '+a+' '+b)
            routes.append({'space':key,'title':t[0],'path':t[1:]})
    # Articles share the same graph as concepts. Load their text only after
    # register() has checked source containment and graph references.
    register('core',raw['nodes'],raw['edges'],raw['routes'])
    for node in nodes.values():
        if node['type']=='doc':
            node.update(body=(BASE/node['source']).read_text('utf-8-sig'),
                        article=True,sns='',msns=[])
    if profile:
        path=profile.resolve()
        check(path.is_relative_to(ROOT) and not path.is_relative_to(BASE),'profile must be outside the core and inside the distribution')
        sys.path.insert(0,str(path/'navigation'))
        spec=importlib.util.spec_from_file_location('adapter',path/'navigation/profile.py')
        adapter=importlib.util.module_from_spec(spec);spec.loader.exec_module(adapter)
        key=adapter.NAMESPACE
        check(key!='core' and re.fullmatch('[a-zA-Z0-9_-]+',key),'namespace')
        roots[key]=path
        register(key,*adapter.build(path))
    adjacent={i:set() for i in nodes}
    for e in edges:
        a,b=e['from'],e['to']
        adjacent[a].add(b);adjacent[b].add(a)
    visited=set();remaining=['S-ATLAS']
    while remaining:
        i=remaining.pop()
        if i not in visited:visited.add(i);remaining+=list(adjacent[i]-visited)
    check(len(visited)==len(nodes),'unreachable '+str(set(nodes)-visited))
    return roots,nodes,edges,routes

def export(roots,nodes,edges,routes):
    for ns,root in roots.items():
        local=[n for n in nodes.values() if n['space']==ns]
        links=[e for e in edges if (nodes[e['from']]['space']==nodes[e['to']]['space']=='core')==(ns=='core')]
        tours=[t for t in routes if t['space']==ns]
        serial=[dict(source=nodes[e['from']]['uri'],predicate=e['label'],target=nodes[e['to']]['uri']) for e in links]
        meta=[{k:v for k,v in n.items() if k not in ('path','body')} for n in local]
        nav=root/'navigation';index=nav/'README.md'
        write(nav/'graph.json',json.dumps(dict(namespace=ns,nodes=meta,edges=serial,routes=tours),indent=2,ensure_ascii=False)+'\n')
        def ref(p,i,short=False):
            n=nodes[i];l=i if short else n['title'].replace('|','·')
            return '['+l+']('+rel(p,nodepath(n,roots))+')'
        def tour(index,t):
            return '**'+t['title']+'**\n\n'+' → '.join(ref(index,i,True) for i in t['path'])
        home='readme.md' if ns=='core' else 'README.md'
        title="System of Systems" if ns=='core' else ns+" · Experimental Programme"
        contents=[f'# {title} · Navigation',f'[Home](../{home}) · [JSON graph](graph.json)', 'Each card shows the direction of every relationship. Follow incoming links to trace the sources. Local codes identify graph nodes. DMCs are reserved for Data Modules.', '## Guided routes']
        contents.extend(tour(index,t) for t in tours)
        bytype=collections.defaultdict(list)
        for n in local:bytype[n['type']].append(n)
        contents.append('## Node index')
        for typ,group in bytype.items():
            if len(group)>150:
                contents.append('### '+typ.capitalize()+' · '+str(len(group)))
                for offset in range(0,len(group),64):
                    block=group[offset:offset+64]
                    contents.append('<details><summary>'+block[0]['id']+' … '+block[-1]['id']+'</summary>\n\n'+' · '.join(ref(index,n['id'],True) for n in block)+'\n\n</details>')
                continue
            contents.append('### '+typ.capitalize()+' · '+str(len(group))+'\n\n'+'\n'.join('- '+ref(index,n['id'])+' · \x60'+n['id']+'\x60' for n in group))
        write(index,'\n\n'.join(contents)+'\n')
        adj=collections.defaultdict(list)
        for e in links:
            adj[e['from']].append(('out',e['to'],e['label']))
            adj[e['to']].append(('in',e['from'],e['label']))
        for n in local:
            i=n['id'];p=nodepath(n,roots);src=ROOT/n['path']
            body=n['body'] if not n.get('article') else '[Open the full document]('+rel(p,src)+')'
            lines=[f'[{title}]({rel(p,index)}) · [Source]({rel(p,src)})', '# '+n['title'],'\x60'+n['uri']+'\x60',n['summary'],body]
            for direction,h in [('out','Outgoing relationships'),('in','Incoming relationships')]:
                items=[(j,label) for way,j,label in adj[i] if way==direction]
                if not items:continue
                lines.append('## '+h)
                rows=[]
                for j,label in items:
                    left,right=('This node',ref(p,j)) if direction=='out' else (ref(p,j),'This node')
                    rows.append('- '+left+' → '+label+' → '+right+' · \x60'+j+'\x60')
                lines.append('\n'.join(rows))
            write(p,'\n\n'.join(lines)+'\n')

def render(roots,nodes,edges,routes,destination):
    # Isolate article anchors. Batch short non-document cards for speed.
    diagrams={}
    def diagram(m):
        # The source subset uses simple directed flowcharts with quoted labels.
        labels={};conn=[]
        for line in m[1].strip().splitlines()[1:]:
            for key,shape,caption in re.findall(r'(\w+)([\[{])"([^"]+)"[\]}]',line):
                labels[key]=(shape,caption)
            edge=re.sub(r'[\[{]"[^"]+"[\]}]','',line.strip())
            link=re.fullmatch(r'(\w+)\s*(-->|-\.->)\s*(?:\|([^|]+)\|)?\s*(\w+)',edge)
            if not link:return m[0]
            conn.append((link[1],(link[3] or '').strip('"'),link[4],link[2]=='-.->'))
        if not conn or any(a not in labels or b not in labels for a,l,b,dashed in conn):return m[0]
        dot_executable=shutil.which('dot')
        if not dot_executable:
            return '| From | Relation | To |\n| --- | --- | --- |\n'+'\n'.join(
                '| '+labels[a][1]+' | '+(l or '→')+(' (dashed)' if dashed else '')+' | '+labels[b][1]+' |'
                for a,l,b,dashed in conn)
        dot=['digraph { graph [pad=.15,ranksep=.42,bgcolor="white",nodesep=.22];node [shape=box,style="filled,rounded",fillcolor="#e2f2ef",color="#2b776d",fontcolor="#113648",fontname="Helvetica",fontsize=13,margin=".16,.10"];edge [color="#377875",fontname="Helvetica",fontsize=11,fontcolor="#1f5260",arrowsize=.7]']
        for k,(shape,caption) in labels.items():dot.append(k+' [label='+json.dumps(caption,ensure_ascii=False)+(',shape=diamond' if shape=='{' else '')+']')
        for a,l,b,dashed in conn:
            dot.append(a+' -> '+b+' [label='+json.dumps(l,ensure_ascii=False)+(',style=dashed' if dashed else '')+']')
        svg=subprocess.check_output([dot_executable,'-Tsvg'],input=('\n'.join(dot)+'\n}').encode())
        token='NAVFIGURE'+str(len(diagrams))
        diagrams[token]='<img alt="'+html.escape(' · '.join(labels[k][1] for k in labels),quote=True)+'" src="data:image/svg+xml;base64,'+base64.b64encode(svg).decode()+'">'
        return token
    marker='NAV_SPLIT_9c43d2'
    def convert(txt):
        txt=re.sub(r'</?(?:details|summary|strong)>','',txt)
        txt=re.sub(r'\x60\x60\x60mermaid\n(.*?)\x60\x60\x60',diagram,txt,flags=re.S)
        result=subprocess.check_output(['pandoc','--quiet','--sandbox','--no-highlight','--from=gfm-raw_html','--to=html5','--wrap=none'],input=txt.encode('utf8')).decode()
        for key,drawing in diagrams.items():result=result.replace(key,drawing)
        return result
    short=[n['body'] for n in nodes.values() if not n.get('article')]
    parts=re.split(r'<h1(?: [^>]*)?>'+marker+r'</h1>',convert(('\n\n# '+marker+'\n\n').join(short)))
    check(len(parts)==len(short),'document split')
    stream=iter(parts);dataset=[]
    for n in nodes.values():
        obj={k:v for k,v in n.items() if k!='body'}
        obj['html']=(convert(n['body']) if n.get('article') else next(stream)).strip()
        dataset.append(obj)
    files={}
    for key,root in roots.items():
        for f in sorted(root.rglob('*')):
            if not f.is_file() or '__pycache__' in f.parts:continue
            local=f.relative_to(root).as_posix()
            if local.startswith('navigation/') and local not in ('navigation/core.json','navigation/CONTRACT.md','navigation/README.md','navigation/graph.json'):continue
            b=f.read_bytes()
            files[f.relative_to(ROOT).as_posix()]=base64.b64encode(gzip.compress(b,compresslevel=6,mtime=0)).decode()
    for n in nodes.values():
        check(n['path'] in files,n['path'])
        if 'registerPath' in n:check(n['registerPath'] in files,n['registerPath'])
    data=compact(dict(nodes=dataset,edges=edges,routes=routes,files=files)).replace('<','\\u003c')
    ui=(HERE/'reader.html.in').read_text('utf-8')
    check(ui.count('/*__DATA__*/')==1,'UI marker')
    write(destination,ui.replace('/*__DATA__*/',data))
    print('Offline viewer',destination,destination.stat().st_size)
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--profile',type=Path,help='Optional trusted implementation directory with navigation/profile.py')
    a.add_argument('--html',type=Path,help='Also render standalone HTML with Pandoc')
    args=a.parse_args()
    roots,nodes,edges,routes=build(args.profile)
    export(roots,nodes,edges,routes)
    print(len(nodes),'nodes',len(edges),'relations',len(routes),'routes',dict(collections.Counter(n['type'] for n in nodes.values())))
    if args.html:render(roots,nodes,edges,routes,args.html)

