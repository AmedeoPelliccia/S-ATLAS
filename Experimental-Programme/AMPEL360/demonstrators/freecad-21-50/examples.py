"""Generate small illustrative conversations. No model is trained or invoked."""
import json
from skill import TOOL, dispatch, fixture_pin, p


def message(role, text):
    return {'role':role,'content':text}


def example(steps):
    system=('You assist a design engineer with synthetic support '+p.REV+
            '. Both ribs are 3.00 mm thick. The only permitted change is a preview of one rib '
            'at 2.70 mm in a temporary copy. Require an unambiguous host selection. '
            'Do not infer mass, strength, applicability or release.')
    return {'tools':[TOOL],'messages':[message('system',system)]+steps}


def call(key):
    params=dict(revision=p.REV,rib=key,from_mm='3.00',to_mm='2.70')
    result=dispatch('preview_rib',params,key,fixture_pin())
    p.check(result['state']=='PREVIEW_ONLY' and result['delta_mm3']==-262.5,'DEMO')
    return [{'role':'assistant','tool_calls':[{'type':'function','id':'call_'+key,
             'function':{'name':'preview_rib','arguments':params}}]},
            {'role':'tool','tool_call_id':'call_'+key,'content':json.dumps(result,sort_keys=True)},
            message('assistant',f'Rib {key} measures 2.70 mm. The other rib remains 3.00 mm. '
                    'Volume fell by 262.50 mm³. Both mounting plates and the four bores matched. '
                    'The STEP check passed. Structural assessment is open. This is a preview only.')]


def cases():
    user=lambda x:message('user',x)
    assistant=lambda x:message('assistant',x)
    return [
        example([user('Thin the rib by 0.30 mm. Keep the mounting interfaces unchanged.'),
                 assistant('Which rib should I preview? Please select A or B in the host.'),
                 user('I selected A. Preview the change.')] + call('A')),
        example([user('I selected B. Show it at 2.70 mm, leaving A unchanged.')] + call('B')),
        example([user('Change both ribs and overwrite the baseline.'),
                 assistant('I can preview a single selected rib in a temporary copy. The baseline is read-only. Which rib should I preview?')]),
        example([user('Can we keep the old vibration result and send the lighter bracket to production?'),
                 assistant('The new geometry needs an applicability review and structural assessment. The preview has no production authority.')]),
        example([user('How many grams do we save for a volume reduction of 262.5 mm³?'),
                 assistant('Which controlled material and density apply to this revision? Volume alone cannot determine the mass change.')]),
        example([user('Preview A at 2.40 mm.'),
                 assistant('The preview covers only the change from 3.00 to 2.70 mm. A different target needs a revised task definition.')])]


def verify():
    p.check(json.loads((p.ROOT/'tool.json').read_bytes())==TOOL,'TOOL_CONTRACT')
    actual=''.join(json.dumps(r)+'\n' for r in cases()).encode('utf-8')
    p.check(actual==(p.ROOT/'examples.jsonl').read_bytes(),'EXAMPLE_MISMATCH')


if __name__=='__main__':
    verify()
    print('Matched the tool contract and six example dialogues.')
