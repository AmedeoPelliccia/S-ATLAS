[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 729 · G1

`AMPEL360/LAYOUT-729`

A rejected · B rejected · C rejected

### G1 layout

`1001101101` from R01 to R10. Ribs present · R01, R04, R05, R07, R08, R10. Mass **161.420 g**. Cost index **197.796**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47451051 | 0.07548949 | 90.55390 | 1 | access |
| B | Rejected | 0.47451051 | 0.17548949 | 90.55390 | 1 | access |
| C | Rejected | 0.54568709 | 0.00431291 | 104.13698 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d8f7d674dd2c005b9d80094b880c85e74af543e1fbb381809dae17d865341c98`
- C · `ddd5f1f8bd023ae78494003fc504efb75ae45bbdd3615f1ee6195f4a753767a0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
