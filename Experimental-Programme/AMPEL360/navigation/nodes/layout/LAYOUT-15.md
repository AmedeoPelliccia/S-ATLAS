[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 15 · G1

`AMPEL360/LAYOUT-15`

A rejected · B rejected · C rejected

### G1 layout

`1111000000` from R01 to R10. Ribs present · R01, R02, R03, R04. Mass **157.891 g**. Cost index **182.502**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.86059105 | -2.31059105 | 532.84893 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.86059105 | -2.21059105 | 532.84893 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 3.28967971 | -2.73967971 | 612.77627 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `43649d1e9f41010f0bd0d07a1c514b774c04116c10b195c6427845c0a0b4778f`
- C · `ba7d683c4716279c8a3dd140c26a26d686deec2e3365f92c158effc6732dedca`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
