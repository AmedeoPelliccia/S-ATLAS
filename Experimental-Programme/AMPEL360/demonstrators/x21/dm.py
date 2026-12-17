"""Issue 6 draft XML. Project-only DMC allocation, no production authority."""
from xml.etree import ElementTree as ET
from pathlib import Path
import hashlib

XSI='http://www.w3.org/2001/XMLSchema-instance'
ET.register_namespace('xsi',XSI)
SCHEMA='http://www.s1000d.org/S1000D_6/xml_schema_flat/'
DEFAULT='S1000D-H-04-10-0301-00A-022A-D'
ACT='AMPEL360-A-00-00-0000-00A-00WA-D'
PCT='AMPEL360-A-00-00-0000-00A-00PA-D'
COMMON='AMPEL360-A-21-20-0000-00A-042A-A'
LANG='EN-US'
DATE=('2026','12','16')
ATTRS=[('SerialNo','Aircraft serial number','Serial number of the simulated aircraft.'),
       ('series','Series','Series option in the simulated configuration record.'),
       ('mountCode','Pack support','Support assembly fitted to the cooling pack.'),
       ('cabinConfig','Cabin interface','Cabin-side vibration interface.')]
def sub(parent,tag,value=None,**attrs):
    e=ET.SubElement(parent,tag,attrs)
    if value is not None:e.text=str(value)
    return e

def code(node,dmc):
    m,d,s,t,a,l,i,loc=dmc.split('-')
    return sub(node,'dmCode',modelIdentCode=m,systemDiffCode=d,systemCode=s,
        subSystemCode=t[0],subSubSystemCode=t[1],assyCode=a,disassyCode=l[:2],
        disassyCodeVariant=l[2:],infoCode=i[:3],infoCodeVariant=i[3:],itemLocationCode=loc)

def ident(e):
    v=e.attrib
    return '-'.join([v['modelIdentCode'],v['systemDiffCode'],v['systemCode'],
        v['subSystemCode']+v['subSubSystemCode'],v['assyCode'],v['disassyCode']+v['disassyCodeVariant'],
        v['infoCode']+v['infoCodeVariant'],v['itemLocationCode']])

def ref(node,dmc):
    code(sub(sub(node,'dmRef'),'dmRefIdent'),dmc)

def dmc_for(series,topic):
    sdc={'STD':'A','CUSTOM':'B'}[series]
    sns={'50':'50-0100-00A-040A','90':'90-0000-00A-042A'}[topic]
    return f'AMPEL360-{sdc}-21-{sns}-A'

def filename(dmc,work='01'):
    return f'DMC-{dmc}_000-{work}_{LANG}.XML'

def start(dmc,tech,info,kind='descript',work='01',conditions=None):
    dm=ET.Element('dmodule',{'{'+XSI+'}noNamespaceSchemaLocation':SCHEMA+kind+'.xsd'})
    top=sub(dm,'identAndStatusSection')
    address=sub(top,'dmAddress')
    name=sub(address,'dmIdent')
    code(name,dmc)
    sub(name,'language',languageIsoCode='en',countryIsoCode='US')
    sub(name,'issueInfo',issueNumber='000',inWork=work)
    details=sub(address,'dmAddressItems')
    sub(details,'issueDate',year=DATE[0],month=DATE[1],day=DATE[2])
    title=sub(details,'dmTitle')
    sub(title,'techName',tech)
    sub(title,'infoName',info)
    status=sub(top,'dmStatus',issueType='new')
    sub(status,'security',securityClassification='01')
    for role in ['responsiblePartnerCompany','originator']:
        sub(sub(status,role,enterpriseCode='ZZZZZ'),'enterpriseName','S-ATLAS simulation')
    if dmc!=ACT:
        ref(sub(status,'applicCrossRefTableRef'),ACT)
    ap=sub(status,'applic')
    display='All' if not conditions else ' / '.join(conditions.values())
    sub(sub(ap,'displayText'),'simplePara',display)
    if conditions:
        op=sub(ap,'evaluate',andOr='and')
        for k,v in conditions.items():
            sub(op,'assert',applicPropertyIdent=k,applicPropertyType='prodattr',applicPropertyValues=v)
    ref(sub(status,'brexDmRef'),DEFAULT)
    sub(sub(status,'qualityAssurance'),'unverified')
    return dm,sub(dm,'content')

def xml(root):
    ET.indent(root,space='  ')
    return ET.tostring(root,encoding='utf-8',xml_declaration=True)+b'\n'

def paragraph(description,title,*lines):
    item=sub(description,'levelledPara')
    sub(item,'title',title)
    for line in lines:sub(item,'para',line)
    return item

def act():
    dm,c=start(ACT,'AMPEL360','Applicability cross-reference table','appliccrossreftable')
    ref(sub(c,'refs'),PCT)
    root=sub(c,'applicCrossRefTable')
    attrs=sub(root,'productAttributeList')
    for key,name,desc in ATTRS:
        item=sub(attrs,'productAttribute',id=key,**({'productIdentifier':'primary'} if key=='SerialNo' else {}))
        sub(item,'name',name)
        sub(item,'displayName',name)
        sub(item,'descr',desc)
    ref(sub(root,'productCrossRefTableRef'),PCT)
    return xml(dm)

def pct(products,work):
    dm,c=start(PCT,'AMPEL360','Products cross-reference table','prdcrossreftable',work)
    root=sub(c,'productCrossRefTable')
    for attrs in products:
        row=sub(root,'product')
        for key,_,_ in ATTRS:
            sub(row,'assign',applicPropertyIdent=key,applicPropertyType='prodattr',applicPropertyValue=attrs[key])
    return xml(dm)

def distribution():
    dm,c=start(COMMON,'Air distribution','Description of function')
    paragraph(sub(c,'description'),'Distribution path',
              'The distribution ducts carry conditioned air from the cooling pack to the cabin outlets.',
              'The support assembly is outside the air flow path.')
    return xml(dm)

def branch(product):
    series=product['series']
    data={k:product[k] for k,_,_ in ATTRS if k!='SerialNo'}
    detail,context=[dmc_for(series,i) for i in ('50','90')]
    dm,c=start(detail,'Cooling pack support','Description',work='02',conditions=data)
    description=sub(c,'description')
    paragraph(description,'Support assembly',
       f"The cooling pack has bracket {product['part_number']} and support {product['mountCode']}.",
       f"The bracket has {product['rib_count']} diagonal ribs in five bays.",
       *product['load_path']['sentences'])
    paragraph(description,'Applicable interface',
       f"The support connects the pack to the structure at interface {product['cabinConfig']}.",
       f"This combination applies to the {series} configuration.")
    sys,body=start(context,'Integrated environmental control system','Description of function',conditions=data)
    ref(sub(body,'refs'),detail)
    desc=sub(body,'description')
    paragraph(desc,'Vibration transmission path',
       f"The pack transmits vibration through support {product['mountCode']} to the cabin structure.",
       f"The cabin interface {product['cabinConfig']} dissipates vibration energy.")
    if series=='CUSTOM':
        paragraph(desc,'Cabin interface','An additional damping treatment in the cabin structure limits the floor response to vibration from the pack.')
    else:
        paragraph(desc,'Pack interface','The compliant support limits the transmission of pack vibration to the cabin structure.')
    return {filename(detail,'02'):xml(dm),filename(context):xml(sys)}

def applicable(xmlbytes,product):
    ap=ET.fromstring(xmlbytes).find('identAndStatusSection/dmStatus/applic')
    expr=ap.find('evaluate')
    if expr is None:
        return ap.findtext('displayText/simplePara')=='All' and not ap.findall('.//assert')
    clauses=expr.findall('assert')
    if expr.get('andOr')!='and' or len(clauses)!=3: return False
    if {a.get('applicPropertyIdent') for a in clauses}!={'series','mountCode','cabinConfig'}:return False
    return all(a.get('applicPropertyType')=='prodattr' and 
               product.get(a.get('applicPropertyIdent'))==a.get('applicPropertyValues') for a in clauses)

def products(blob):
    items={}
    for p in ET.fromstring(blob).findall('./content/productCrossRefTable/product'):
        assigns=p.findall('assign')
        rec={z.get('applicPropertyIdent'):z.get('applicPropertyValue') for z in assigns}
        if len(assigns)!=4 or set(rec)!={t[0] for t in ATTRS} or rec['SerialNo'] in items: raise ValueError('PCT_CONFLICT')
        items[rec['SerialNo']]=rec
    return items

def resolve(package,serial):
    tables=[k for k in package if k.startswith('DMC-'+PCT+'_')]
    if len(tables)!=1: raise ValueError('PCT_COUNT')
    prod=products(package[tables[0]]).get(serial)
    if prod is None:raise ValueError('UNKNOWN_MSN')
    picked=sorted(k for k,b in package.items() if ET.fromstring(b).get('{'+XSI+'}noNamespaceSchemaLocation')==SCHEMA+'descript.xsd' and applicable(b,prod))
    expected=sorted([filename(COMMON)]+[filename(dmc_for(prod['series'],t),'02' if t=='50' else '01') for t in ('50','90')])
    if picked!=expected:raise ValueError('APPLICABILITY')
    return picked

