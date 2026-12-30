[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 120 · G1

`AMPEL360/LAYOUT-120`

A rejected · B rejected · C rejected

### G1 layout

`0001111000` from R01 to R10. Ribs present · R04, R05, R06, R07. Mass **155.013 g**. Cost index **162.632**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.07130309 | -0.52130309 | 310.89055 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.07130309 | -0.42130309 | 310.89055 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.23199855 | -0.68199855 | 357.52414 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c8e7358bbbaee0c5c06d2895558c92f1c096ca4966963132d47f214b369b0d4d`
- C · `09b9d2f88026fe324f425a4edf6642a67ce29e0e320a1cfee76180f20a5ba386`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
