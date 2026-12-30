[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 413 · G1

`AMPEL360/LAYOUT-413`

A rejected · B rejected · C rejected

### G1 layout

`1011100110` from R01 to R10. Ribs present · R01, R03, R04, R05, R08, R09. Mass **160.931 g**. Cost index **212.478**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47231574 | 0.07768426 | 96.05033 | 1 | access |
| B | Rejected | 0.47231574 | 0.17768426 | 96.05033 | 1 | access |
| C | Rejected | 0.54316310 | 0.00683690 | 110.45788 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `688ad80a8a585bb41c61bae3553d98653446e6c703e0b87c7b870de3af10da9c`
- C · `ec8ab5006f94cfdbbe7e7059dcf589e93e5777aca861920834a541083dc0a1ab`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
