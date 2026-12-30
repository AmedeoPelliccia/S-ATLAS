[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 684 · G1

`AMPEL360/LAYOUT-684`

A rejected · B rejected · C rejected

### G1 layout

`0011010101` from R01 to R10. Ribs present · R03, R04, R06, R08, R10. Mass **160.338 g**. Cost index **158.593**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61919129 | -0.06919129 | 235.73691 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.61919129 | 0.03080871 | 235.73691 | 1 | nominal stress, access |
| C | Rejected | 0.71206998 | -0.16206998 | 271.09744 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4956560d6b080cbf315d0de2a20b2a6516be0db62650b4e6e68815cb95810d69`
- C · `a13a5fa6c6d68e208e48ba185862512db270077dfee980700314d53c4d87e547`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
