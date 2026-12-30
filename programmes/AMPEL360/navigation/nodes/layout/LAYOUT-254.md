[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 254 · G1

`AMPEL360/LAYOUT-254`

A rejected · B rejected · C rejected

### G1 layout

`0111111100` from R01 to R10. Ribs present · R02, R03, R04, R05, R06, R07, R08. Mass **167.768 g**. Cost index **218.422**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82080016 | -0.27080016 | 296.85965 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.82080016 | -0.17080016 | 296.85965 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.94392018 | -0.39392018 | 341.38859 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f037b685ff466a82e282c20e547e718f34be4f064d4fa3bd592cc6d6916632a9`
- C · `3a8a1620c10569b4c656a9b71fe0eb10845e282aec8a9d235cae4962bacb9188`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
