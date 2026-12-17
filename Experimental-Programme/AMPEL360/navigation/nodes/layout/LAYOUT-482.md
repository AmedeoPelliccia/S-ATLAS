[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 482 · G1

`AMPEL360/LAYOUT-482`

A rejected · B rejected · C rejected

### G1 layout

`0100011110` from R01 to R10. Ribs present · R02, R06, R07, R08, R09. Mass **158.472 g**. Cost index **163.880**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79938562 | -0.24938562 | 236.18188 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79938562 | -0.14938562 | 236.18188 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91929346 | -0.36929346 | 271.60916 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f1db90d61180e1efeda3a0936209adb13ce42dd435b25c1fb3883d7da0be7eb4`
- C · `c2115bd7b0300b8567ffa33a20bb9c289ae7db00f059e926ee242f35028a7be3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
