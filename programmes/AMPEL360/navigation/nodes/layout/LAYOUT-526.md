[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 526 · G1

`AMPEL360/LAYOUT-526`

A rejected · B rejected · C rejected

### G1 layout

`0111000001` from R01 to R10. Ribs present · R02, R03, R04, R10. Mass **157.528 g**. Cost index **154.766**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.69641297 | -1.14641297 | 389.50397 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.69641297 | -1.04641297 | 389.50397 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.95087491 | -1.40087491 | 447.92956 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `145bed152b88329fa68105c7b937d06db3b91d67a57642e31e734f7fa88e008e`
- C · `bd0140fd75fe6ad1789a8968b5939d8e5b3dfe1f7d29a6281542ad374020f36e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
