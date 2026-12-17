[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 493 · G1

`AMPEL360/LAYOUT-493`

A rejected · B rejected · C rejected

### G1 layout

`1011011110` from R01 to R10. Ribs present · R01, R03, R04, R06, R07, R08, R09. Mass **165.005 g**. Cost index **221.127**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44699613 | 0.10300387 | 94.83525 | 2 | access |
| B | Rejected | 0.44699613 | 0.20300387 | 94.83525 | 2 | access |
| C | Rejected | 0.51404555 | 0.03595445 | 109.06054 | 2 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6f8adef67e243bce3e31757f9e65e67bfe9a2172f25ea8fbca4ee6723dec34b8`
- C · `84b923ee380d3e0e8868e413dbbe23e435980368aa88d888d5f528c37f707861`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
