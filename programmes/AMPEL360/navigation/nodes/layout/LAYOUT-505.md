[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 505 · G1

`AMPEL360/LAYOUT-505`

A rejected · B rejected · C rejected

### G1 layout

`1001111110` from R01 to R10. Ribs present · R01, R04, R05, R06, R07, R08, R09. Mass **164.523 g**. Cost index **220.313**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44066206 | 0.10933794 | 94.82713 | 1 | access |
| B | Rejected | 0.44066206 | 0.20933794 | 94.82713 | 1 | access |
| C | Rejected | 0.50676137 | 0.04323863 | 109.05121 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b9a569fe1583ee385235a72825b305a71d0ff63eef4a24547100cd3c28175549`
- C · `5865c81e89614ee671914105025d7cb61123eb6f0a5b00633dd9ec013cc7d095`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
