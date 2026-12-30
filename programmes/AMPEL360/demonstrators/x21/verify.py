"""Replay the three test groups, then bind the saved XSD screens to actual XML bytes."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,json
import xml.etree.ElementTree as ET
import exchange as x
import load_path, test_dm, test_exchange, test_load_path, audit_dm

def confirm(rule,reason):
    if not rule:raise ValueError(reason)

def compare_sentences(sources,series,blob):
    # This profile fixes the position of the claim. It does not interpret arbitrary prose.
    selection=sources['disposition_'+series]['choice']
    expected=load_path.resolve(sources,series,selection)['sentences']
    received=[''.join(p.itertext()) for p in ET.fromstring(blob).findall(
        './content/description/levelledPara[1]/para')][2:]
    return dict(expected=expected,received=received,
                semantic_verdict='ACCEPT' if received==expected else 'REJECT')

def run(snapshot):
    snap=Path(snapshot).resolve()
    src,lock=x.load_sources()
    base=test_exchange.run(snap)
    policy=test_load_path.run(snap)
    audit=audit_dm.audit(snap/'csdb')
    report=x.read(x.BASE/'checks/issue6.json')
    confirm(report['screen']=='PASS' and all(i['xsd_valid'] for i in report['documents'])
            and {r['file']:r['sha256'] for r in report['documents']}==audit['sha256'],'ISSUE6_SCREEN_STALE')
    results={}
    for entry in x.read(snap/'load_path_trace.json')['records']:
        series=entry['series']
        path=snap/entry['current_dm']['ref']
        results[series]=compare_sentences(src,series,path.read_bytes())
        confirm(results[series]['semantic_verdict']=='ACCEPT','POSITIVE_CASE')
    with TemporaryDirectory() as td:
        tmp=Path(td)/'negative'
        mutations=test_dm.run(snap/'csdb',tmp)
        ctrl=mutations['false_nha']
        blob=(tmp/ctrl['file']).read_bytes()
        nr=x.read(x.BASE/'checks/false_nha_issue6.json')
        doc,=nr['documents']
        confirm(nr['screen']=='PASS' and doc['xsd_valid'] and not doc['brex']['failed'] and
            x.sha(blob)==ctrl['sha256']==doc['sha256'] and doc['file']==ctrl['file'],'CONTROL_STALE')
        results['FALSE_NHA']=compare_sentences(src,'CUSTOM',blob)
        confirm(results['FALSE_NHA']['semantic_verdict']=='REJECT' and ctrl['semantic_audit']=='REJECTED',
                'SEMANTIC_FALSE_ACCEPT')
    counts={k:r['tests_passed'] for k,r in (
        ('exchange',base),('relations',policy),('xml_mutations',mutations))}
    return dict(profile=x.VERSION,result='PASS',groups=counts,total=sum(counts.values()),
        xml_checked_by_hash=len(audit['sha256']),msn=len(audit['applicability_by_msn']),
        structural_evidence='Saved Issue 6 reports matched by SHA-256. No XSD or BREX rerun in this command.',
        false_control_sha256=ctrl['sha256'],readback=results)
if __name__=='__main__':
    print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else x.BASE/'output'),indent=2))

