[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 463 · G1

`AMPEL360/LAYOUT-463`

A rejected · B rejected · C rejected

### G1 layout

`1111001110` from R01 to R10. Ribs present · R01, R02, R03, R04, R07, R08, R09. Mass **166.082 g**. Cost index **225.326**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.73780138 | -0.18780138 | 235.91104 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.73780138 | -0.08780138 | 235.91104 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.84847159 | -0.29847159 | 271.29770 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `10442fea08428d4b066b1bdb0525cd58773d52ebf74dff16b1a86f18a21e15e1`
- C · `cf59c62617c971b6dc2d93db27b041748863165d891557ec5ed57600b65c6e19`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
