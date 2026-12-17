"""SAT-X21-NHA-001 — resolve the first load receiver for one configuration.

Only synthetic frozen sources are accepted by the surrounding X21 replay.
A hold is a request for engineering review, never a fallback to generic prose.
"""
from pathlib import Path
import json
from jsonschema import Draft202012Validator

RULE='SAT-X21-NHA-001'
SPEC=json.loads(Path(__file__).with_name('load_path.schema.json').read_text('utf-8-sig'))
Draft202012Validator.check_schema(SPEC)
CHECK=Draft202012Validator(SPEC)

def gate(test,code):
    if not test:raise ValueError('HOLD_'+code)

def key(node):
    return node['id'],node['revision'],node['occurrence']

def derive(option,stack,baseline,catalog,plm,stress):
    for record in (catalog,plm,stress):
        gate(CHECK.is_valid(record),'SOURCE_SHAPE')
    gate(catalog['owner']=='CM','CATALOG')
    gate(plm['owner']=='PLM' and plm['relation']=='PART_OF','PLM')
    gate(stress['owner']=='STRESS' and stress['relation']=='TRANSFERS_LOAD_TO','STRESS')
    gate(len({o['id'] for o in (catalog,plm,stress)})==3,'SOURCE_COLLISION')
    gate(stack['baseline']==baseline['id'],'BASELINE')
    context=dict(baseline=baseline['id'],baseline_revision=baseline['revision'],
        series=option['series'],msns=option['msns'],stack=stack['id'],stack_revision=stack['revision'],
        cabin=option['profile']['id'],station='PACK-01')
    gate(all(r['scope']==context for r in (catalog,plm,stress)),'SCOPE')
    by_occ={n['occurrence']:n for n in catalog['nodes']}
    gate(len(by_occ)==len(catalog['nodes']),'DUPLICATE_OCCURRENCE')
    def find(ptr):
        n=by_occ.get(ptr['occurrence'])
        gate(n is not None and key(ptr)==key(n),'UNRESOLVED_OCCURRENCE')
        return n
    gate(plm['subject']==stress['subject'],'DIFFERENT_SUPPORTS')
    support=find(plm['subject'])
    gate((support['id'],support['revision'])==(stack['support_id'],stack['support_revision']),'SUPPORT_REVISION')
    gate(sum(n['id']==support['id'] for n in by_occ.values())==1,'AMBIGUOUS_SUPPORT')
    nha=find(plm['targets'][0])
    receiver=find(stress['targets'][0])
    gate(key(support) not in [key(nha),key(receiver)],'SELF_REFERENCE')
    def label(n):return ' '.join(n['name'].replace('-',' ').split())
    term=label(receiver)
    gate(term and 'next higher assembly' not in term and
        not {'primary','secondary','nha'}.intersection(term.split()),'UNSUPPORTED_TERM')
    gate(sum(label(n)==term for n in by_occ.values())==1,'AMBIGUOUS_TERM')
    if key(receiver)==key(nha):
        mode='NHA'
        lines=['The '+nha['name']+' is the next higher assembly (NHA) of the support.',
               'The support transfers the cooling pack loads to the NHA.']
    else:
        mode='NAMED_RECEIVER'
        lines=['The support transfers the cooling pack loads to the '+receiver['name']+'.']
    return dict(rule=RULE,subject=support,nha=nha,receiver=receiver,mode=mode,
                sentences=lines,part_of=plm['id'],transfers_load_to=stress['id'])

def resolve(sources,series,choice):
    gate(series in ('STD','CUSTOM') and choice in ('STACK-I','STACK-L'),'SELECTION')
    return derive(sources['cabin_'+series],sources['stack_'+choice[-1]],sources['baseline'],
        sources.get('catalog_'+series),sources.get('plm_'+series),sources.get('stress_'+series))

def check_request(e,sources):
    """Derive again at the receiver. Neither a hash nor an author-supplied mode is sufficient."""
    p=e['payload'];series=e['series'];opt=sources['cabin_'+series]
    decision=sources['disposition_'+series]
    stack=sources['stack_'+p['choice'][-1]]
    gate((decision['choice'],decision['id'],decision['purpose'],decision['publish'])==
         (p['choice'],p['record'],'AUTHORISE_DRAFT_ONLY',False),'CM_DECISION')
    gate(e['msns']==opt['msns']==decision['msns'] and decision['scope']==series,'MSNS')
    gate(p['part_number']==stack['part_number'] and p['support']==stack['support_id']
         and p['interface']==opt['profile']['id'],'CONFIGURATION')
    trusted={f'sources/{k}.json':v for k,v in decision['digest_set'].items()}
    refs={s['ref']:s['sha256'] for s in e['sources']}
    gate(len(refs)==len(e['sources']) and set(refs)==set(trusted)|{'sources/disposition_'+series+'.json'}
         and all(refs.get(k)==h for k,h in trusted.items()),'RELATION_REFERENCES')
    gate(p['load_path']==resolve(sources,series,p['choice']),'SEMANTIC_MISMATCH')

