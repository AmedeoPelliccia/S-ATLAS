[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 80 · G1

`AMPEL360/LAYOUT-80`

A rejected · B rejected · C rejected

### G1 layout

`0000101000` from R01 to R10. Ribs present · R05, R07. Mass **145.376 g**. Cost index **136.367**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.77235081 | -1.22235081 | 320.67180 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.77235081 | -1.12235081 | 320.67180 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.03820343 | -1.48820343 | 368.77257 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `99cf30f26a2b8e687926b85b5bc5610eea235d3e451e76f9f02f1d7c85483262`
- C · `f540cf3e3ec5fc5240c5032eb6e0b430bc370bf19c173c228d7baf1894e441ba`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
