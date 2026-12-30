[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1002 · G1

`AMPEL360/LAYOUT-1002`

A rejected · B rejected · C rejected

### G1 layout

`0101011111` from R01 to R10. Ribs present · R02, R04, R06, R07, R08, R09, R10. Mass **166.936 g**. Cost index **184.881**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44587432 | 0.10412568 | 90.53248 | 1 | access |
| B | Rejected | 0.44587432 | 0.20412568 | 90.53248 | 1 | access |
| C | Rejected | 0.51275547 | 0.03724453 | 104.11236 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b87efdaa3256d81178097cb70c39997eda600b16a403609d2c94cb80a77be4e2`
- C · `4d36f74b961cc12889b4d53d7eeba21ef5670caf4fc03a9944f4a900d3f270f0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
