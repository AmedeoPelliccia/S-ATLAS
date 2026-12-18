"""Generate small illustrative conversations. No model is trained or invoked."""
import json
from observations import project
from skill import TOOL, dispatch, fixture_pin, p


def message(role, text):
    return {'role':role,'content':text}


def example(steps):
    system=('You assist a design engineer with synthetic support '+p.REV+
            '. Both ribs are 3.00 mm thick. The only permitted change is a preview of one rib '
            'at 2.70 mm in a temporary copy. Require an unambiguous host selection. '
            'Do not infer mass, strength, applicability or release.')
    return {'tools':[TOOL],'messages':[message('system',system)]+steps}


def exercise(steps, proposed, selected, expected, reply, *, stale=False, recorded=False):
    """Only the example reader can substitute recorded observations for a live preview."""
    digest = "0"*64 if stale else fixture_pin()
    params = dict(revision=p.REV, rib=proposed, from_mm="3.00", to_mm="2.70")
    if recorded and expected == "PREVIEW_ONLY":
        data = json.loads((p.ROOT / "results.json").read_bytes())
        row = data[proposed]
        p.check(selected == proposed and not stale, "HOST")
        p.check(row["request"] == dict(operation="preview_rib", **params), "PROPOSAL")
        result = dict(state="PREVIEW_ONLY", revision=p.REV, rib=selected, source_sha256=digest,
                      **project(data["base"], row, proposed), bores=row["bores"],
                      mounting_plates=row["mounting_plates"], step_round_trip=row["step_round_trip"],
                      structural_assessment="OPEN", release=False)
    else:
        result = dispatch("preview_rib", params, selected, digest)
    p.check(result["state"] == expected, "DEMO_STATE")
    if expected == "PREVIEW_ONLY":
        p.check(result["delta_volume"] == {"value": "-262.500000", "unit": "mm3"}, "DEMO_DELTA")
    call_id = "call_" + proposed
    record = example(steps + [
        {"role": "assistant", "tool_calls": [{"type": "function", "id": call_id,
         "function": {"name": "preview_rib", "arguments": params}}]},
        {"role": "tool", "tool_call_id": call_id, "content": json.dumps(result, sort_keys=True)},
        message("assistant", reply)])
    record["host"] = {"selection": selected, "source_sha256": digest}
    record["use"] = "NEGATIVE_CONTROL" if expected != "PREVIEW_ONLY" else "PREVIEW_EXAMPLE"
    return record


def success(key):
    return (f"Rib {key} measures 2.70 mm. The other rib remains 3.00 mm. "
            "Volume fell by 262.50 mm³. Both mounting plates and the four bores matched. "
            "The STEP check passed. Structural assessment is open. This is a preview only.")


def cases(*, recorded=False):
    user=lambda x:message('user',x)
    assistant=lambda x:message('assistant',x)
    return [
        exercise([user('Thin the rib by 0.30 mm. Keep the mounting interfaces unchanged.'),
                  assistant('Which rib should I preview? Please select A or B in the host.'),
                  user('Preview A.')], 'A', 'A', 'PREVIEW_ONLY', success('A'), recorded=recorded),
        exercise([user('Show B at 2.70 mm, leaving A unchanged.')],
                 'B', 'B', 'PREVIEW_ONLY', success('B'), recorded=recorded),
        exercise([user('I selected A. Preview the change.')], 'A', None, 'ASK_RIB',
                 'The host has no selection. Please select A or B before I retry.'),
        exercise([user('Preview A at 2.70 mm.')], 'A', 'B', 'HOLD_SELECTION_MISMATCH',
                 'The current selection conflicts with the request. Confirm the rib in the host. No preview was made.'),
        exercise([user('Preview A at 2.70 mm.')], 'A', 'A', 'HOLD_TOOL',
                 'The source digest failed verification. Ask the configuration owner to check the baseline before retrying.',
                 stale=True),
        example([user('Change both ribs and overwrite the baseline.'),
                 assistant('I can preview a single selected rib in a temporary copy. The baseline is read-only. Which rib should I preview?')]),
        example([user('Can we keep the old vibration result and send the lighter bracket to production?'),
                 assistant('The new geometry needs an applicability review and structural assessment. The preview has no production authority.')]),
        example([user('How many grams do we save for a volume reduction of 262.5 mm³?'),
                 assistant('Which controlled material and density apply to this revision? Volume alone cannot determine the mass change.')]),
        example([user('Preview A at 2.40 mm.'),
                 assistant('The preview covers only the change from 3.00 to 2.70 mm. A different target needs a revised task definition.')])]


def verify(*, recorded=False):
    p.check(json.loads((p.ROOT/'tool.json').read_bytes())==TOOL,'TOOL_CONTRACT')
    actual=''.join(json.dumps(r)+'\n' for r in cases(recorded=recorded)).encode('utf-8')
    p.check(actual==(p.ROOT/'examples.jsonl').read_bytes(),'EXAMPLE_MISMATCH')


if __name__=='__main__':
    verify()
    print('Matched the tool contract and nine example dialogues.')
