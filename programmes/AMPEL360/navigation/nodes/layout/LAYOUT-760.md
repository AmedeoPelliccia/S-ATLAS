[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 760 · G1

`AMPEL360/LAYOUT-760`

A rejected · B rejected · C rejected

### G1 layout

`0001111101` from R01 to R10. Ribs present · R04, R05, R06, R07, R08, R10. Mass **162.231 g**. Cost index **183.323**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.58645962 | -0.03645962 | 247.38424 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.58645962 | 0.06354038 | 247.38424 | 1 | nominal stress, access |
| C | Rejected | 0.67442856 | -0.12442856 | 284.49188 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `1e342da41ac75b0a3253d592563e7a1428b0c341c7490a95a8aacc635e38e198`
- C · `07179558ef40e50d5b0b594c711caae4520462278a3df3cb0e03930a0bba247e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
