[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 709 · G1

`AMPEL360/LAYOUT-709`

A rejected · B rejected · C rejected

### G1 layout

`1010001101` from R01 to R10. Ribs present · R01, R03, R07, R08, R10. Mass **156.770 g**. Cost index **184.274**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82975503 | -0.27975503 | 244.80627 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.82975503 | -0.17975503 | 244.80627 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95421829 | -0.40421829 | 281.52721 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f25dfb6de333bbebd528e4eb76dc84f8a6b3d57a7a0d17f7b5bf8c33045d4a2b`
- C · `5904679ba9bd94258e8fdf151c36111ef6af39a4926a39b377f87ac07baba2de`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
