[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1012 · G1

`AMPEL360/LAYOUT-1012`

A rejected · B rejected · C rejected

### G1 layout

`0010111111` from R01 to R10. Ribs present · R03, R05, R06, R07, R08, R09, R10. Mass **162.315 g**. Cost index **216.878**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.55549402 | -0.00549402 | 250.13546 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.55549402 | 0.09450598 | 250.13546 | 1 | nominal stress, access |
| C | Rejected | 0.63881812 | -0.08881812 | 287.65578 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b0406aec9a58abd8a4064d6c42a7772b125a934aa93e652aae98f7c0473d8e76`
- C · `97306d7b26bf19171eb6026a411b83b570b874275b0e474f4f86d379cf2e848e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
