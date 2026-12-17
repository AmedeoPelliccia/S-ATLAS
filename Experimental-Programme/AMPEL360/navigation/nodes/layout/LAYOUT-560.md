[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 560 · G1

`AMPEL360/LAYOUT-560`

A rejected · B rejected · C rejected

### G1 layout

`0000110001` from R01 to R10. Ribs present · R05, R06, R10. Mass **150.836 g**. Cost index **136.917**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.53036478 | -0.98036478 | 317.12480 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.53036478 | -0.88036478 | 317.12480 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.75991949 | -1.20991949 | 364.69351 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3c34276dc136aa0f3367448e7b3f8aa6ae6d4398e6d4a6d092dde78ae006cd9b`
- C · `557a9b0204ca2aa9bd4fb587414640ee39cb3acf3a734e4e04b4f26f952a3fbc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
