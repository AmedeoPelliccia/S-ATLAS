from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as met
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
import json,validate,sys,os
from reportlab.lib.pagesizes import A4
data=validate.read('dossier.json')
cards=data['subsystems']
st=data['stages']
sources=data['sources']
log=validate.run()
Path("test-results.txt").write_text(log+'\n',encoding='utf8',newline='\n')
for name,file in [('R','calibri'),('B','calibrib'),('L','calibril')]:
    met.registerFont(TTFont(name,os.path.join(os.getenv('FONTDIR','C:/Windows/Fonts'),file+'.ttf')))
out="S-ATLAS_21_ECS_v"+data['version']
W,H=A4
pdf=canvas.Canvas(out+".pdf",pagesize=A4,invariant=1,lang="en-GB")
pdf.setTitle("S-ATLAS | 21 Environmental control | Interoperability dossier")
pdf.setAuthor("S-ATLAS • Architecture study")
dark="#102C42"; ink="#1C3547"; muted="#476174"; teal="#006D6B"; aqua="#DDF1EC"; mid="#B9D2D1"; pale="#F0F5F7"; amber="#97511F"; cream="#FFF0E1"; white='#FFFFFF'
m=36;w=W-2*m; md=['# S-ATLAS · System 21 — Environmental control','**S-ATLAS-ECS-021 / v0.1.0 / 16 December 2026 / LC-A proposal**',f'[Report index](../../docs/REPORTS.md) · [PDF]({out}.pdf)']; p=0; y=0
def box(x,t,b,h,color):
    pdf.setFillColor(HexColor(color));pdf.rect(x,H-t-h,b,h,stroke=0,fill=1)
def line(x,t,b,col=mid):
    box(x,t,b,0.65,col)
def width(s,f,z):return met.stringWidth(s,f,z)
def txt(x,t,s,z=10,f='R',col=ink,align='l'):
    if align=='r':x-=width(s,f,z)
    if x+width(s,f,z)>W-10:print('WIDE',p,s)
    pdf.setFillColor(HexColor(col));pdf.setFont(f,z);pdf.drawString(x,H-t-z*.81,s)
def wrap(s,b,z=10,f='R'):
    out=[]
    for part in s.split('\n'):
        a=''
        for word in part.split():
            tmp=(a+' '+word).strip()
            if width(tmp,f,z)>b and a:out.append(a);a=word
            else:a=tmp
            if width(word,f,z)>b+1:print('WORD',p,word,b)
        out.append(a)
    return out
def block(x,t,ss,z=10,f='R',col=ink,lh=1.21):
    for i,a in enumerate(ss):txt(x,t+i*z*lh,a,z,f,col)
    return t+len(ss)*z*lh
def start(cat,title,sub='',num=None):
    global p,y
    p+=1
    pdf.bookmarkPage('p'+str(p))
    pdf.addOutlineEntry((num+'   ' if num else '')+title,'p'+str(p))
    box(0,0,W,5,teal);txt(m,22,"S-ATLAS",13,'B',dark);txt(m+62,25,'/    21     ENVIRONMENTAL CONTROL',9,'B',teal)
    txt(W-m,25,cat.upper(),8.8,'B',muted,'r')
    line(m,43,w)
    line(m,798,w)
    txt(m,808,'S-ATLAS-ECS-021     /     v0.1.0     •     16 DEC 2026     /     LC-A PROPOSAL',8.4,'B',muted)
    txt(W-m,806,f'{p:02d}   /   19',10,'B',teal,'r')
    y=58
    if num:
        box(m,y,64,28,teal);txt(m+9,y+6,num,18,'B',white)
        z=22
        while width(title,'B',z)>w-75:z-=0.5
        txt(m+74,y+3,title,z,'B',dark);y+=36
    else:
        z=26
        while width(title,'B',z)>w:z-=0.5
        txt(m,y,title,z,'B',dark);y+=36
    md.append('## '+((num+' · ') if num else '')+title)
    if sub:
        y=block(m,y,wrap(sub,w,12.4,'B'),12.4,'B',teal)+10;md.append('**'+sub+'**')
def end():
    print(p,round(y), 'OVERFLOW' if y>792 else '')
    pdf.showPage()
def head(s):
    global y
    txt(m,y+3,s,13.3,'B',dark);y+=24;md.append('### '+s)
def para(s,z=11.2):
    global y
    y=block(m,y,wrap(s,w,z),z,'R',ink,1.26)+10
    md.append(s)
def note(h,s,alert=False,z=10.6):
    global y
    ss=wrap(s,w-27,z)
    ht=35+len(ss)*z*1.22
    c=amber if alert else teal
    box(m,y,w,ht,cream if alert else aqua);box(m,y,3,ht,c);txt(m+13,y+9,h,10.6,'B',c)
    block(m+13,y+24,ss,z,'R',ink,1.22);y+=ht+11;md.append('**'+h+'**\n\n'+s)
def table(labels,rows,cols,z=10.5,pad=6,lh=1.2,link=False):
    global y
    cols=cols+[round(w-sum(cols),2)]
    def mk(row):return '| '+' | '.join(str(v).replace('\n',' · ').replace('|','/').strip() for v in row)+' |'
    if link:
        import re
        def index_entry(row):
            sns,title,focus,page=row
            anchor=re.sub(r'[^a-z0-9 -]','',title.lower()).replace(' ','-')
            return [f'[{sns}](#{sns}--{anchor})',title,focus,page]
        md_rows=[index_entry(row) for row in rows]
    else:
        md_rows=rows
    md.append(mk(labels)+'\n'+mk(['---']*len(labels))+'\n'+'\n'.join(mk(r) for r in md_rows))
    box(m,y,w,22,dark);x=m
    for b,a in zip(cols,labels):
        txt(x+7,y+6,a,9.0,'B',white);x+=b
    y+=22
    for i,row in enumerate(rows):
        lines=[wrap(s,b-14,z,('B' if j==0 else 'R')) for j,(s,b) in enumerate(zip(row,cols))]
        ht=max(len(ss) for ss in lines)*z*lh+pad*2
        if not i%2:box(m,y,w,ht,pale)
        x=m
        for j,(b,ss) in enumerate(zip(cols,lines)):
            block(x+7,y+pad,ss,z,('B' if j==0 else 'R'),(teal if j==0 else ink),lh);x+=b
        if link:pdf.linkRect('',f'p{i+5}',(m,H-y-ht,W-m,H-y),relative=0,thickness=0)
        y+=ht;line(m,y,w)
    y+=12
start("Interoperability dossier    /    eWTW","21   Environmental control","From requirements to technical publication planning")
para("Start with pack cooling. When the test point changes, the reviewer must be able to trace the declared cooling capacity to the model, the configuration tested and the publication entries that need review. A value in kW alone cannot establish that link.",12)
note("Proposed decision  /  start with 21-50","Use the operating point as the shared identifier. Keep the cycle selection open and check how changes propagate to 21-90. Use 21-20 as an independent control only while flow and distribution interfaces remain unchanged.")
head("Index of the ten SNS data sheets")
table(["SNS","Scope in Table 4","Test focus","Page"],[[c['sns'],c['title'],c['focus'],str(i+5).zfill(2)] for i,c in enumerate(cards)],[54,205,222],10.6,6.6,1.19,True)
para("Select a row in the PDF index to open a data sheet. See pages 2–4 for methods and boundaries, pages 15–17 for the integrated case, P0 index and results, and pages 18–19 for sources and limitations.",10.4)
note("Study status  /  70 handoffs to verify","Each sheet identifies seven ways an exchange could lose meaning and one priority test. The checks run so far use synthetic data. Attributing a fault to a product, standard or supplier requires evidence from an actual exchange.",True)
end()
start("01   /   Method","One product tree, multiple views","What to retain now and which links to prepare for later phases")
para("The SNS classifies a function. The PBS identifies a part and its position. A single unit can support several functions. Manage the links between SNS entries and programme objects as a many-to-many relationship, with an owner for each authoritative data item.")
head("Proposed work environments for the baseline configuration")
table(["Domain","LC-A  /  controlled source","Future interface to test"],[
["Requirements","Versioned records in Git. Stable IDs for requirements, functions and cases. A KNOT records the decision. KNUs hold studies and evidence.","RM and MBSE. Exchange ReqIF data and SysML v2 elements. Use API access where supported."],
["Product definition","Existing PBS and source CAD. Use FreeCAD or a parametric CadQuery generator and identify the editable source.","PDM/PLM. Export to STEP. Compare occurrences, attributes and views after reimport."],
["Analysis","Python or Modelica with a manifest of inputs and dependencies. Keep analysis scripts separate from airborne code.","CAE, simulation management and co-simulation. Qualify each interface for the tool versions in use."],
["Production","Synthetic examples of positions, operations, serial numbers, batches and deviations. No separate MBOM in LC-A.","Derived manufacturing bill of materials, MES and quality management. Link the as-built configuration to the design."],
["V&V and compliance","Register criteria, cases, runs and evidence. Keep the item open if any input or justification is missing.","Test bench or HIL, test management and compliance dossier. Identify the as-tested article."],
["Support","TPuBS view linked to the PBS, preliminary DMRL index and illustration plan. One entry may support several tasks.","LSA and CSDB. Applicability, XML data, XSD and BREX checks, technical validation and IETP."]],[100,212],10.65,7.8)
head("eWTW scope")
para("The study assumes the LC-A proposal of 14 December 2026. Each programme has one active configuration and one reference version. Git preserves the history. The synthetic IDs in this dossier create no additional parts, customer variants or baselines.")
note("Applicability criterion","Record each function as proposed, allocated, shared, excluded with justification or pending decision. For an excluded function, retain the decision and the criterion for reopening it. The listed technologies and work environments are candidates.",False)
end()
start("02   /   Digital thread","Seven handoffs to check","How to read codes R, D, C, P, V, Q and L across the ten data sheets")
para("Each row is a checkpoint. Plan V&V and compliance when defining the requirement. Production and certification use distinct evidence and can proceed in parallel. Each sheet supplements the common references with those specific to its function.")
table(["ID","Path","Minimum exchange contract","References"],[[k,v["path"],v["contract"],v["standards"]+'\n'+' · '.join(v['sources'])] for k,v in st.items()],[30,102,249],10.25,7)
para("¹ DO-160 covers environmental testing of equipment. Tests of the installed ECS have their own objectives. Assess the relevance of DO-178C and DO-254 to airborne software and electronic hardware within the assurance scope. This study assigns no assurance levels.",10.1)
head("Information that must travel with the data")
para("The exchange record includes the source ID and revision, relationship type, target ID, configuration, operating condition, physical meaning, unit, tolerance, source of the criterion, owner and status. For a result, also record the run and input hashes.")
note("Change rule","Compare records before and after import. Suspend downstream use if an essential field is missing. When a source changes, review only the dependencies supported by evidence. The designated authority decides on release.")
end()
start("03   /   Allocation","Boundaries between shared functions","An additional functional relationship need not create another part")
table(["Interface","Proposed allocation criterion","PBS check"],[
["21-00 / 90","The general view owns the common index. Integration owns emergent requirements, modes and tests involving multiple subsystems.","Avoid duplicating parts or manuals solely because the views differ."],
["21-10 / 30","The source supplies air. Cabin pressure control governs pressure and its associated valves and indications.","Keep the compressor map and cabin profile separate. Link them by station and scenario."],
["21-20 / 30 / 60","Classify valves by the function they control. Where functions share an actuator, retain multiple links to the same occurrence.","Check the primary function, command authority and cross-references."],
["21-20 / 80 / 90","Air distribution to racks, coolant supply and integrated capacity can describe the same load from three perspectives.","Use one rack ID. Distinguish ports and services. Specify the interface with the equipment owner."],
["21-40 / 50 / 60","Heating and cooling include local controls. Zone temperature control coordinates the actuators.","A shared pack has one physical definition. Link functions even if they require no separate part."],
["21-50 / 70","Condensation may contribute to air treatment. Identify the moisture removal requirement separately.","Count the separator and drain once each. Reconcile energy and water balances."],
["21-80 / other networks","Allocate the service by load and contractual boundary. Include exchanges with systems outside the ECS where applicable.","Extending the circuit to propulsion networks requires an approved interface."]],[108,219],10.8,7.5)
head("Open decisions")
para("The supplied extract of Table 4 defines the titles and scope. Seals, demisting, anti-g systems, waveguides and special treatments remain in the SNS catalogue. Justify their inclusion in the civil demonstrator individually. A system code alone cannot establish what is installed.")
note("Traceability rule","Record the programme alias separately from the SNS code. Local reference 021-510 locates the e-pack. The project must decide separately which rules govern the DMC, InfoCode, ICC and illustration identifiers.",True)
end()
for c in cards:
    num=c['sns']
    start("Functional data sheet    /    "+num,c["title"],c["focus"],num)
    para(c["scope"],10.8)
    note("Specific references   /   "+'  '.join(c["sources"]),c["standards"],False,10.05)
    t=c['test']
    rows=[[a['id']+'\n'+st[a['stage']]['name'],a['environment']+'\n'+a['flow'],a['hypothesis_and_check']] for a in c['links']]
    table(["ID and stage","Work environment and data exchanged","Potential gap and proposed check"],rows,[77,222],10.25,6.3,1.18)
    note(t['id']+'   /   '+t['gap']+'    •    '+c['owner'],t['scenario']+'  Expected evidence — '+t['evidence'],True,10.25)
    para("Attributes to retain  /  "+", ".join(c["exchange_keys"])+".",10.35)
    o=c['p0']
    para(o['id']+'   /   '+o['dm']+'   •   '+o['illustration']+'. '+o['condition']+'.',10.3)
    end()
start("04   /   Pilot case","21-50   From requirement to P0 entry","Synthetic review triggered by a change in the test point")
para("Consider a demonstration of total cooling capacity at the specified pack stations. The requirement remains open until the value, conditions, tolerances and acceptance rule are defined. This example tests only the identity of the operating point.")
head("Minimum data for operating point CP-A")
table(["Data group","Data to fix for a future physical test"],[
["Requirement and criterion","ID and revision, mode, operating regime, total or sensible cooling capacity, unit, tolerance, allowable uncertainty and source of the criterion."],
["Stations and air","Inlet and outlet IDs, pressure and temperature with their definitions, humidity and flow basis. Specify whether the flow refers to dry or moist air."],
["Energy transfer","Energy balance, treatment of condensate, heat sink conditions and power input. State the boundaries and assumptions before comparing results."],
["Configuration","Model, revision, solver, properties, inputs, test configuration, instruments and calibration. Identify the technology only after selection."]],[128],10.5,6)
head("Which objects need review if CP-A changes?")
table(["Node","Depends on","Action in the demonstration"],[
["RUN-50","CP-A","Repeat the calculation. Record the inputs, version and result."],
["EV-50","RUN-50","Check whether the report covers the new point and criterion."],
["INT-90","EV-50","Review the scenario that uses pack performance."],
["P0-50 / P0-90","EV-50 / INT-90","Review dependent descriptions and figures without releasing them."],
["P0-20","Independent¹","Keep the entry unchanged in this test graph only."]],[108,103],10.5,6.4)
para("In the sample, CP-A identifies the point only. Physical verification will also require comparison of the attributes and units above, even if the ID stays the same.",10.6)
para("¹ If the flow, port conditions or network geometry also change, add the link to 21-20 and repeat the analysis. An incomplete graph can produce false negatives.",10.15)
note("Open decision   /   KNOT-EWTW-ECS-001","Use the same external contract to compare air, vapour and combined cycles. Keep the studies as separate evidence. The dossier leaves the cycle open and creates no separate physical configuration for each alternative.",True,10.2)
end()
start("05   /   Publications","Preliminary publication index P0","Ten proposed DMRL entries with illustrations and prerequisites")
para("Each entry represents an information need. One entry may lead to several Data Modules or merge with another entry. P0 codes are local keys. The project business rules must still define DMC and ICN numbering.")
table(["ID","Proposed content","Planned illustration","Prerequisite or constraint"],[[s['p0'][k] for k in ['id','dm','illustration','condition']] for s in cards],[52,148,147],10,5.5)
head("From function to publishable content")
para("For a description, link the function and interface to the design source. For a procedure, add the analysed task, resources and authorised criteria. For spares, link the position, P/N and any approved replacements. Each illustration must identify the correct occurrences.",10.65)
note("Check before authoring","Check the origin and status of every value. Design limits, production acceptance limits and in-service thresholds serve different purposes. A change triggers review of the affected entries. Release requires the specified approvals.",False,10.3)
end()
start("06   /   Tests and priorities","Synthetic check results","Results from validate.py using the sample records in the package")
para("The validator compares the SNS code, baseline, subject and one distinguishing field per sheet. For each case it checks a valid record, one with the field changed and one with the field missing. The values are local test symbols unrelated to actual hardware or flight data.",10.9)
table(["ID","Field compared","Expected value","Rejected value","Result¹"],[[c['test']['id'],c['test']['field'],c['test']['required'][c['test']['field']],c['test']['invalid'],'3 / 3'] for c in cards],[41,126,133,126],10.3,5.9)
para("¹ All 30 comparisons produced the expected result. The additional propagation case reached five dependent nodes and left control P0-20 unchanged. These checks do not establish the completeness of the real graph, the physics of the ECS or the validity of the criteria.",10.35)
head("First experiment with actual tools")
para("1. The pack lead identifies a KNU with the documented point and source requirement. The V&V lead records the criterion and prepares a simulated test report separate from the prediction.",10.6)
para("2. Export from the model and reimport into the receiving environment. Change only the CP reference. Keep the original and final files, tool versions, logs and differences. Repeat the exchange with a different physical condition under the same ID.",10.6)
para("3. The publications lead compares the expected P0 entries with those flagged. Close the gap only if the valid case passes, the changes are detected and each impact or exclusion can be explained. Record false positives and false negatives.",10.6)
note("Status of the 70 handoffs","All require testing in an actual exchange. Classify each result as preserved, loss reproduced, inconclusive or not applicable with justification. Distinguish limitations of the standard, profile, tool, data and process.",True,10.2)
end()
for group,title,subtitle in [('A',"ECS requirements and references","A  /  Airworthiness and technical criteria"),('B',"Standards and exchange data","B  /  Development, models, production and support")]:
    start("07   /   Source register",title,subtitle)
    if group=='A':
        para("The selected EASA paragraphs support the civil CS-25 study. The Easy Access working texts and the Amendment 28 page do not establish an agreed certification basis. Verify editions, applicability and means of compliance before formal use.",10.5)
    else:
        para("The public summaries confirm the scope of each reference. Field mappings, programme editions and exchange rules still require agreement. This register does not claim a full audit of standards available for purchase.",10.5)
    for s in sources:
        if not s['id'].startswith(group):continue
        ss=wrap(s["use"],w-45,9.95)
        ht=25+len(ss)*11.25
        line(m,y,w)
        txt(m+1,y+5,s['id'],10,'B',teal)
        txt(m+39,y+5,s['title'],10.45,'B',dark)
        block(m+39,y+18,ss,9.95,'R',muted,1.13)
        links=[]
        for j,url in enumerate(s['urls']):
            right=W-m-54*(len(s['urls'])-1-j)
            txt(right,y+5,'Source '+str(j+1)+' ↗',9.15,'B',teal,'r')
            pdf.linkURL(url,(right-47,H-y-16,right,H-y),relative=0,thickness=0)
            links.append('[Source '+str(j+1)+']('+url+')')
        md.append("**"+s["id"]+" · "+s["title"]+"** — "+s["use"]+" "+' · '.join(links))
        y+=ht+1
    y+=9
    if group=='A':para("SAE ARPs provide recommended engineering practices. AIRs provide background information. The programme remains responsible for test selection and acceptance criteria.",9.9)
    else:para("Scope sources • Table 4, System 21 — Environmental control, extract supplied for this dossier. LC-A_Configurazione-di-base_SSOT-PUB.md, Q+ATLANTIDE proposal of 14 December 2026. Compiled on 16 December 2026.",9.9)
    end()
pdf.save()
Path(out+'.md').write_text('\n\n'.join(md)+'\n',encoding='utf8',newline='\n')
