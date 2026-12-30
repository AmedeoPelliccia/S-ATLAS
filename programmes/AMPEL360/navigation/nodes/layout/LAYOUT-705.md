[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 705 · G1

`AMPEL360/LAYOUT-705`

A rejected · B rejected · C rejected

### G1 layout

`1000001101` from R01 to R10. Ribs present · R01, R07, R08, R10. Mass **153.483 g**. Cost index **161.137**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.61188204 | -1.06188204 | 351.96099 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.61188204 | -0.96188204 | 351.96099 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.85366435 | -1.30366435 | 404.75514 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `864e3490d4a5705da8dcb4e565a2196b79f6d1445c71412a208baae3ebf577bd`
- C · `54e9a36bc2011c8569899260b39e3e2146466105707ac60837b7ecc2333b45a1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
