[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 90 · G1

`AMPEL360/LAYOUT-90`

A rejected · B rejected · C rejected

### G1 layout

`0101101000` from R01 to R10. Ribs present · R02, R04, R05, R07. Mass **156.089 g**. Cost index **158.831**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.97374981 | -0.42374981 | 310.65503 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.97374981 | -0.32374981 | 310.65503 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.11981229 | -0.56981229 | 357.25328 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c5923d8ff51d58e43df63a34278761ce2cff61c3158c5b2b702af07d8869c345`
- C · `cd87f85f7971736571c7ca4db4c4cea3d3427cb29521e61b7b0586cfc5079e02`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
