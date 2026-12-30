[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 420 · G1

`AMPEL360/LAYOUT-420`

A rejected · B rejected · C rejected

### G1 layout

`0010010110` from R01 to R10. Ribs present · R03, R06, R08, R09. Mass **153.803 g**. Cost index **155.845**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.63809828 | -0.08809828 | 249.81987 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.63809828 | 0.01190172 | 249.81987 | 0 | nominal stress |
| C | Rejected | 0.73381303 | -0.18381303 | 287.29285 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c52dd896098450446e47ba4778e8838380af8b389e2143bb00b5990e5e9c2ada`
- C · `f51e36ccc9ea1e15b117324bca18b5a0134148eed7ac14e2ab130006fc9af101`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
