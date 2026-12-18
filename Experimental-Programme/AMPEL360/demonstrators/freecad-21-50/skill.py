"""One model-facing tool. A trusted host supplies the selection and pinned source."""
from pathlib import Path
import argparse
import json
import tempfile
import pilot as p
from observations import project
from hashlib import sha256

# Local reproducibility pin. An operational host must independently authenticate its inputs.
RESULTS_SHA256='8c640e0eff65a734cadb91921715e8577e56115c84ab2ec94ff0b8d9122051c6'

TOOL = {
    'type':'function',
    'function':{
        'name':'preview_rib',
        'description':('Preview exactly one selected rib on the isolated demonstration support. '
                       'Ask which rib when ambiguous. Never infer a selection or issue a release.'),
        'parameters':{
            'type':'object','additionalProperties':False,
            'required':['revision','rib','from_mm','to_mm'],
            'properties':{
                'revision':{'type':'string','enum':[p.REV]},
                'rib':{'type':'string','enum':['A','B']},
                'from_mm':{'type':'string','enum':['3.00']},
                'to_mm':{'type':'string','enum':['2.70']}
            }
        }
    }
}


def dispatch(name, arguments, selected, digest):
    """The host binds selected and digest. They cannot be supplied in the model's JSON."""
    if name!='preview_rib' or type(arguments) is not dict or 'operation' in arguments:
        return {'state':'BLOCK_OPERATION'}
    proposal={'operation':name, **arguments}
    decision=p.gate(proposal)
    if decision!='PREVIEW_ONLY':
        return {'state':decision}
    if selected not in ('A','B'):
        return {'state':'ASK_RIB'}
    if proposal['rib']!=selected:
        return {'state':'HOLD_SELECTION_MISMATCH'}
    try:
        p.check(digest==fixture_pin(), 'STALE_BASE')
        p.check(p.HAS_FREECAD, 'FREECAD_UNAVAILABLE')
        with tempfile.TemporaryDirectory() as tmp:
            dst=Path(tmp)/(selected+'.FCStd')
            before=p.preview(proposal,p.ROOT/'base.FCStd',digest,dst)
            obs,_=p.measurements(dst,dst.with_suffix('.step'),selected)
            return {'state':'PREVIEW_ONLY','revision':p.REV,'rib':selected,
                    'source_sha256':digest, **project(before,obs,selected),
                    'bores':obs['bores'],'mounting_plates':obs['mounting_plates'],
                    'step_round_trip':obs['step_round_trip'],'structural_assessment':'OPEN',
                    'release':False}
    except (ValueError,RuntimeError,OSError) as exc:
        return {'state':'HOLD_TOOL','reason':str(exc)}


def unique(pairs):
    record={}
    for k,v in pairs:
        p.check(k not in record,'DUPLICATE_KEY')
        record[k]=v
    return record


def fixture_pin():
    raw=(p.ROOT/'results.json').read_bytes()
    p.check(sha256(raw).hexdigest()==RESULTS_SHA256,'STALE_REPORT')
    return json.loads(raw,object_pairs_hook=unique)['base']['fcstd_sha256']


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--selection',choices=['A','B'],help='Host selection, separate from the model call')
    parser.add_argument('--call',required=True,help='Function arguments as a JSON object')
    args=parser.parse_args()
    try:
        payload=json.loads(args.call, object_pairs_hook=unique)
        response=dispatch('preview_rib',payload,args.selection,fixture_pin())
    except (OSError,ValueError):
        response={'state':'HOLD_INPUT'}
    print(json.dumps(response,sort_keys=True))
    raise SystemExit(0 if response['state']=='PREVIEW_ONLY' else 2)
