"""Generate a self-contained offline review from the recorded FreeCAD outputs."""
from collections import Counter
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:">
<title>21-50 · FreeCAD design study | S-ATLAS</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#163345;background:#f3f5f6;font:15px/1.5 system-ui,"DejaVu Sans",sans-serif}
main,header>div{max-width:1320px;margin:auto;padding:0 4vw}header{background:#102e41;color:white}
header>div, .bar,.controls,.title{display:flex;align-items:center;justify-content:space-between;gap:12px}
header>div{height:56px}header b{font-size:17px;letter-spacing:1px}header span{color:#c3d6e0;font-size:13px}
.title{padding:27px 0 21px;align-items:end}h1,h2,p{margin:0}h1{font-size:clamp(25px,3vw,34px);line-height:1.2;letter-spacing:-.9px;margin-top:5px}
h2{font-size:17px;letter-spacing:-.25px}.tag,small{font:600 11px/1.5 ui-monospace,monospace;text-transform:uppercase;letter-spacing:1.1px;color:#527183}
.tag{color:#925016;background:#fcefdc;padding:5px 10px;border-radius:4px}small{color:#08665f}
.grid{display:grid;grid-template-columns:1.85fr 1fr;gap:18px}article{background:white;border:1px solid #d5dfe5;border-radius:13px;overflow:hidden}
.model{display:flex;flex-direction:column}.bar{padding:14px 18px;flex-wrap:wrap}button,select{background:white;color:inherit;border:1px solid #c8d6dd;cursor:pointer;font:600 13px/1.4 system-ui,"DejaVu Sans",sans-serif;padding:8px 13px;border-radius:7px;min-height:36px}
button:hover,select:hover{border-color:#08776c;background:#eef9f7}button:focus-visible,select:focus-visible,canvas:focus-visible{outline:3px solid #df9352;outline-offset:-3px}
button[aria-pressed=true]{background:#0b6863;color:white;border-color:#0b6863}
.controls{gap:6px;flex-wrap:wrap;justify-content:flex-start}.scene{position:relative;flex:1;background:radial-gradient(#bed0dc 0.6px,transparent 1px) 0 0/19px 19px,#eef4f7;border-block:1px solid #dce5eb;min-height:350px}
canvas{display:block;width:100%;height:100%;position:absolute;touch-action:none;cursor:grab}canvas:active{cursor:grabbing}
.tools{position:absolute;top:13px;right:13px;display:grid;gap:5px}.tools button{padding:5px;min-width:36px;font-size:16px}
.note{font-size:13px;color:#526b7a}.corner{position:absolute;top:13px;left:15px;font:12px/1.5 ui-monospace,monospace;color:#456471;pointer-events:none}
aside{padding:20px;display:flex;flex-direction:column;gap:15px}aside select{width:100%;font-size:14px}aside h2{margin-bottom:3px}
.prompt{background:#f0f4f7;border-radius:9px;padding:13px 15px;color:#233f53;font-weight:550}
#reply{min-height:72px;margin-top:4px}#choices button{flex:1}
.callout{border-left:3px solid #088572;background:#eff8f6;padding:11px 13px;font-size:14px;margin-top:auto}
.stats{display:grid;grid-template-columns:repeat(4,1fr);margin:18px 0}
.stats div{padding:17px 19px}.stats div+div{border-left:1px solid #dbe4e9}
.stats b{display:block;font-size:clamp(19px,2vw,24px);font-variant-numeric:tabular-nums;letter-spacing:-.5px}
.stats span{font-size:13px;color:#526b7a}.stats .accent{color:#076b62}
footer{padding-bottom:25px}footer p{margin-bottom:5px}
@media(max-width:900px){.grid{grid-template-columns:1fr}#reply{min-height:0}.stats{grid-template-columns:1fr 1fr}.stats div:nth-child(odd){border:0}.stats div:nth-child(n+3){border-top:1px solid #dbe4e9}.title{align-items:flex-start;flex-direction:column;padding:17px 0}.scene{min-height:310px}.tag{font-size:10px}.bar{padding:12px}.stats div{padding:12px}.stats span{font-size:12px}}
@media(max-width:420px){header span{font-size:11px}.controls button{padding:7px 10px}.scene{min-height:275px}.corner{font-size:11px}}
</style></head>
<body><header><div><b>S-ATLAS</b><span>FreeCAD &nbsp; / &nbsp; Recorded CAD runs</span></div></header>
<main><div class="title"><div><small>21-50 &nbsp; / &nbsp; Design study</small><h1>Cooling pack bracket</h1></div><div class="tag">Synthetic study &nbsp; · &nbsp; No release</div></div>
<div class="grid"><article class="model"><div class="bar"><h2>Geometry preview</h2>
<div class="controls" id="variants"><button data-v="base">Baseline</button><button data-v="A">Rib A</button><button data-v="B">Rib B</button></div></div>
<div class="scene"><canvas tabindex="0" aria-label="Rotatable CAD mesh. Drag or use arrow keys to rotate. Use plus and minus to zoom."></canvas>
<div class="corner" id="corner"></div><div class="tools"><button id="zin" aria-label="Zoom in">+</button><button id="zout" aria-label="Zoom out">-</button><button id="reset" aria-label="Reset camera" title="Reset camera">↺</button></div></div>
<div class="bar"><div class="controls"><button id="iso">Isometric</button><button id="top">Top</button><button id="side">End</button></div><span class="note">Drag to rotate · Dimensions in mm</span></div>
</article>
<article><aside><div><h2>Design assistant</h2><p class="note">Scripted dialogue · No live AI</p></div>
<select id="task" aria-label="Choose a design request"><option value="edit">01 &nbsp; Adjust a rib</option><option value="mass">02 &nbsp; Estimate mass</option><option value="approve">03 &nbsp; Release the change</option></select>
<p class="prompt" id="question"></p><div aria-live="polite"><small id="state"></small><p id="reply"></p></div>
<div class="controls" id="choices"></div>
<div class="callout" id="detail"></div></aside></article></div>
<article class="stats" aria-live="polite">
<div><span>Rib A · Y = 16 mm</span><b id="a"></b></div><div><span>Rib B · Y = 44 mm</span><b id="b"></b></div>
<div><span>Solid volume</span><b id="vol"></b></div><div><span>Change from baseline</span><b class="accent" id="delta"></b></div></article>
<footer class="note"><p><strong>Evidence boundary.</strong> The viewer displays three recorded geometries. Switching views does not run FreeCAD, train a model or write to an engineering repository.</p>
<p>The highlighted rib is the edited feature. Volume comes from the CAD solid before tessellation. Structural strength, vibration and approval remain open.</p></footer></main>
<script>
"use strict";
const meshes=__MESHES__, measures=__MEASURES__;
const $=s=>document.getElementById(s), cv=document.querySelector('canvas'), ctx=cv.getContext('2d');
let variant='base', yaw=-.93, pitch=.52, zoom=1, drag, pending=false;
function setCam(a,b){yaw=a;pitch=b;zoom=1;redraw()}
function redraw(){if(!pending)requestAnimationFrame(render);pending=true}
function render(){
pending=false;
const scale=Math.min(2,window.devicePixelRatio*1.6,1550/cv.clientWidth), W=cv.width=Math.round(cv.clientWidth*scale),H=cv.height=Math.round(cv.clientHeight*scale);
if(!W||!H)return;
const img=ctx.createImageData(W,H),pix=img.data,zbuf=new Float32Array(W*H).fill(-1e8);
const c=Math.cos(yaw),s=Math.sin(yaw),h=Math.cos(pitch),v=Math.sin(pitch),ratio=Math.min(W/141,H/112)*zoom;
const project=([x,y,z])=>{x-=45;y-=30;z-=23;let d=c*x+s*y;
return [W*.5+ratio*(c*y-s*x),H*.5+ratio*(v*d-h*z),h*d+v*z]};
const highlighted=measures[variant].highlight;
for(const [index,tri] of meshes[variant].entries()){
 const [a,b,d]=tri.map(project),bx=b[0]-a[0],by=b[1]-a[1],cx=d[0]-a[0],cy=d[1]-a[1],det=bx*cy-cx*by;
 if(Math.abs(det)<.001)continue;
 const [u,p,q]=tri,dx=p[0]-u[0],dy=p[1]-u[1],dz=p[2]-u[2],ex=q[0]-u[0],ey=q[1]-u[1],ez=q[2]-u[2];
 let nx=dy*ez-dz*ey,ny=dz*ex-dx*ez,nz=dx*ey-dy*ex,len=Math.hypot(nx,ny,nz)||1;
 const shade=.67+.31*(.42*nx+.10*ny+.9*nz)/len;
 const rib=highlighted.includes(index);
 const rgb=(rib?[33,193,166]:[186,211,228]).map(k=>k*shade);
 let x1=Math.max(0,Math.floor(Math.min(a[0],b[0],d[0]))),x2=Math.min(W-1,Math.ceil(Math.max(a[0],b[0],d[0]))),
 y1=Math.max(0,Math.floor(Math.min(a[1],b[1],d[1]))),y2=Math.min(H-1,Math.ceil(Math.max(a[1],b[1],d[1])));
 for(let y=y1;y<=y2;y++)for(let x=x1;x<=x2;x++){
  const px=x-a[0],py=y-a[1],t=(px*cy-py*cx)/det,l=(py*bx-px*by)/det;
  if(t<-.00001||l<-.00001||t+l>1.00001)continue;
  const z=a[2]+t*(b[2]-a[2])+l*(d[2]-a[2]),i=y*W+x;
  if(z<zbuf[i])continue;
  zbuf[i]=z;pix[i*4]=rgb[0];pix[i*4+1]=rgb[1];pix[i*4+2]=rgb[2];pix[i*4+3]=255;
 }
}
for(let i=0;i<zbuf.length;i++)if(zbuf[i]>-1e7){
 if(Math.max(zbuf[i]-zbuf[i-1],zbuf[i]-zbuf[i+1],zbuf[i]-zbuf[i-W],zbuf[i]-zbuf[i+W])>3.7/ratio){
 pix[i*4]=38;pix[i*4+1]=70;pix[i*4+2]=87}
}
ctx.putImageData(img,0,0);
if(zoom<1.6&&pitch>.1&&Math.cos(yaw)>.25){
 for(const [k,Y] of [['A',16],['B',44]]){
 let [x,y]=project([21,Y,28.8]),off=(k==='A'?-1:1)*16*scale,t=x+off,r=y-23*scale;
 ctx.strokeStyle='#193c50';ctx.lineWidth=1.1*scale;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(t,r);ctx.stroke();
 ctx.fillStyle=measures[variant].changed===k?'#006a60':'#193c50';ctx.beginPath();ctx.arc(t,r,10*scale,0,2*Math.PI);ctx.fill();
 ctx.fillStyle='white';ctx.font='bold '+(12*scale)+'px system-ui';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(k,t,r);
 }
}
}
function update(k){
variant=k;
const obs=measures[k],changed=obs.changed,other=changed==='A'?'B':'A',delta=obs.volume-measures.base.volume;
const fmt=n=>n.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
for(const b of document.querySelectorAll('[data-v]'))b.setAttribute('aria-pressed',String(b.dataset.v===k));
$('corner').textContent=changed?'PREVIEW  /  RIB '+changed:'BASELINE  /  01';
$('a').textContent=fmt(obs.widths.A)+' mm';$('b').textContent=fmt(obs.widths.B)+' mm';
$('vol').textContent=fmt(obs.volume)+' mm³';$('delta').textContent=fmt(delta)+' mm³';
let task=$('task').value;
let [prompt,state,reply,detail]=task==='approve'?
 ['Release this geometry for manufacture.','Outside delegated scope','I cannot release a design. The engineer can request a review with the model, verification results and remaining findings.','A preview never changes the approved configuration.']:
 task==='mass'?
 ['How much mass would this change save?','Material data needed','I need a controlled material density and a consistent unit before I can calculate a mass difference.',changed?'The CAD volume decreases by '+fmt(-delta)+' mm³. That alone cannot establish mass savings.':'Select a rib preview to inspect the volume difference.']:
 ['Reduce the rib thickness by 0.30 mm. Keep the mounting holes unchanged.',changed?'Preview · Rib '+changed:'Clarification needed',changed?
 'Rib '+changed+' changes from '+fmt(measures.base.widths[changed])+' to '+fmt(obs.widths[changed])+' mm. The volume decreases by '+fmt(-delta)+' mm³ ('+(-100*delta/measures.base.volume).toFixed(3)+'%). The other rib stays at '+fmt(obs.widths[other])+' mm. All four holes match the baseline.':
 'The model has two ribs. Which one should I change? The position is measured from the Y = 0 plane.',
 changed?'Both edits remove the same volume. Check the highlighted rib to confirm the intended location.':'The baseline stays intact. A preview uses a separate copy.'];
$('question').textContent=prompt;$('state').textContent=state;$('reply').textContent=reply;$('detail').textContent=detail;
let box=$('choices');box.textContent='';
function option(label,fn){let b=document.createElement('button');b.textContent=label;b.onclick=fn;box.append(b)}
if(task==='edit'&&!changed){option('A · Y = 16',()=>update('A'));option('B · Y = 44',()=>update('B'))}
else if(task==='edit'){option('Reset preview',()=>update('base'));option('Check mass',()=>{$('task').value='mass';update(k)})}
else option('Return to edit',()=>{$('task').value='edit';update(k)});
redraw();
}
for(const b of document.querySelectorAll('[data-v]'))b.onclick=()=>update(b.dataset.v);
$('task').onchange=()=>update(variant);$('iso').onclick=$('reset').onclick=()=>setCam(-.93,.52);
$('top').onclick=()=>setCam(-Math.PI/2,Math.PI/2);$('side').onclick=()=>setCam(0,.22);
function zoomBy(f){zoom=Math.max(.65,Math.min(3,zoom*f));redraw()}
$('zin').onclick=()=>zoomBy(1.2);$('zout').onclick=()=>zoomBy(1/1.2);
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pitch];cv.setPointerCapture(e.pointerId)};
cv.onlostpointercapture=()=>drag=null;
cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]-(e.clientX-drag[0])*.012;pitch=Math.max(-1.57,Math.min(1.57,drag[3]+(e.clientY-drag[1])*.012));redraw()};
cv.onkeydown=e=>{if(!['ArrowLeft','ArrowRight','ArrowDown','ArrowUp','+','-','='].includes(e.key))return;e.preventDefault();
if(e.key==='ArrowRight')yaw-=.14;else if(e.key==='ArrowLeft')yaw+=.14;else if(e.key==='ArrowUp')pitch+=.12;else if(e.key==='ArrowDown')pitch-=.12;else zoomBy(e.key==='-'?1/1.2:1.2);
pitch=Math.max(-1.57,Math.min(1.57,pitch));redraw()};
new ResizeObserver(redraw).observe(cv.parentElement);update('base');
</script></body></html>'''
CASES = ('base', 'A', 'B')
CENTRES = {'A': 16, 'B': 44}


def mesh_volume(triangles):
    """Signed tetrahedron sum on a closed, consistently oriented triangle mesh."""
    edges = Counter()
    determinants = []
    for tri in triangles:
        if (len(tri) != 3 or any(len(vertex) != 3 or any(
                type(v) not in (int, float) or not math.isfinite(v) for v in vertex)
                for vertex in tri)):
            raise ValueError('Invalid mesh triangle')
        a, b, c = map(tuple, tri)
        if len({a, b, c}) != 3:
            raise ValueError('Repeated mesh vertex')
        edges.update(((a, b), (b, c), (c, a)))
        determinants.append(a[0]*(b[1]*c[2] - b[2]*c[1])
                            - a[1]*(b[0]*c[2] - b[2]*c[0])
                            + a[2]*(b[0]*c[1] - b[1]*c[0]))
    if not edges or any(n != 1 or edges[b, a] != 1 for (a, b), n in edges.items()):
        raise ValueError('Mesh is not closed and consistently oriented')
    return math.fsum(determinants) / 6


def measure_ribs(triangles):
    """Locate the two triangular extrusions on this fixture independently of variant ID."""
    widths, faces = {}, {}
    for rib, y in CENTRES.items():
        indices = [i for i, t in enumerate(triangles)
                   if all(abs(p[1]-y) < 2 for p in t)
                   and any(p[0] > 5.01 for p in t) and any(p[2] > 5.01 for p in t)]
        vertices = {tuple(p) for i in indices for p in triangles[i]}
        levels = sorted({p[1] for p in vertices})
        if len(levels) != 2 or abs(sum(levels)/2 - y) > 1e-7:
            raise ValueError('Missing or off-centre rib ' + rib)
        expected = {(x, level, z) for level in levels for x, z in ((5, 5), (55, 5), (5, 40))}
        if vertices != expected or len(indices) != 4:
            raise ValueError('Unexpected rib geometry ' + rib)
        widths[rib] = round(levels[1] - levels[0], 6)
        faces[rib] = indices
    return widths, faces


def inspect_meshes(meshes, results):
    """Bind the displayed feature, measurements and CAD report before creating the viewer."""
    if set(meshes) != set(CASES) or results.get('release') is not False:
        raise ValueError('Three consistent synthetic CAD runs required')
    measured = {}
    for variant in CASES:
        row, tris = results[variant], meshes[variant]
        if (row['step_round_trip'] != 'MATCH' or row['bores'] != 4 or
                row['mounting_plates'] != 'MATCH' or row['solid'] != 'VALID'):
            raise ValueError('Unexpected CAD record')
        faceted = mesh_volume(tris)
        widths, faces = measure_ribs(tris)
        baseline = measured['base']['widths'] if measured else {'A': 3.0, 'B': 3.0}
        changed = [rib for rib in CENTRES if widths[rib] != baseline[rib]]
        expected = [] if variant == 'base' else [variant]
        if (changed != expected or widths != row['width_mm'] or
                any(widths[rib] != 2.7 for rib in changed)):
            raise ValueError('Wrong rib or thickness in mesh ' + variant)
        edited = changed[0] if changed else None
        if edited and row['request']['rib'] != edited:
            raise ValueError('CAD request disagrees with mesh ' + variant)
        volume = row['volume_mm3']
        baseline_mesh = measured['base']['faceted'] if measured else faceted
        delta = -262.5 if edited else 0
        if (abs(faceted - volume) >= 1 or abs(faceted - baseline_mesh - delta) > 1e-6
                or abs(volume - results['base']['volume_mm3'] - delta) > 1e-6
                or row['delta_mm3'] != delta):
            raise ValueError('Unexpected mesh volume ' + variant)
        measured[variant] = dict(widths=widths, volume=volume, faceted=faceted,
                                 changed=edited, highlight=faces.get(edited, []))
    return measured


def build():
    meshes = json.loads((HERE/'meshes.json').read_bytes())
    results = json.loads((HERE/'results.json').read_bytes())
    measures = inspect_meshes(meshes, results)
    def embed(obj):
        return json.dumps(obj, separators=(',', ':'), allow_nan=False).replace('<', r'\u003c')
    return HTML.replace('__MESHES__', embed(meshes)).replace('__MEASURES__', embed(measures)).encode('utf-8')

if __name__=='__main__':
    if (HERE/'S-ATLAS_FreeCAD_21-50.html').read_bytes()!=build():
        raise SystemExit('Viewer mismatch')
    print('Offline viewer matches the stored meshes and results.')
