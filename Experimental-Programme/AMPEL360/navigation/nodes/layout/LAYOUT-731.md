[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 731 · G1

`AMPEL360/LAYOUT-731`

A rejected · B rejected · C rejected

### G1 layout

`1101101101` from R01 to R10. Ribs present · R01, R02, R04, R05, R07, R08, R10. Mass **167.001 g**. Cost index **212.424**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46182618 | 0.08817382 | 73.15624 | 1 | access |
| B | Rejected | 0.46182618 | 0.18817382 | 73.15624 | 1 | access |
| C | Rejected | 0.53110011 | 0.01889989 | 84.12967 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e9d615f1c3a06c6045b7b665c0d1e23f1d225ee8e0429684e9799afe0b8acc31`
- C · `1edaed73b10e43d7d465a2b089d0e8f7f69b9e9ef761b4eda695bd648e2523f1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
