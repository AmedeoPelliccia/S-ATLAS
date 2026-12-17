[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 340 · G1

`AMPEL360/LAYOUT-340`

A rejected · B rejected · C rejected

### G1 layout

`0010101010` from R01 to R10. Ribs present · R03, R05, R07, R09. Mass **150.593 g**. Cost index **172.758**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.68704885 | -0.13704885 | 249.41784 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.68704885 | -0.03704885 | 249.41784 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.79010618 | -0.24010618 | 286.83051 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a7b3a6f936569bc5894e0e9b7b4c41c4dd747c0053769f7b598d0cdefd9c57d3`
- C · `c93669a4dfdaa09a93d0ee933bf31518551f9ba032ba7d4a2f7b3f6b41bddc76`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
