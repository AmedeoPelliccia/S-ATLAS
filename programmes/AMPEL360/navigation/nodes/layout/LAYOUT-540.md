[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 540 · G1

`AMPEL360/LAYOUT-540`

A rejected · B rejected · C rejected

### G1 layout

`0011100001` from R01 to R10. Ribs present · R03, R04, R05, R10. Mass **154.752 g**. Cost index **163.962**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.02956912 | -0.47956912 | 249.40962 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.02956912 | -0.37956912 | 249.40962 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.18400448 | -0.63400448 | 286.82106 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2d6fcfef74b6cd307b8a452f29af807805c2ad409f27f8e01d767cb8d5dfe004`
- C · `b00ea51789f9ffb8cd2f2556d0f3f85d99b1f5e94d1f3d0fdc0c872f455d0c7e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
