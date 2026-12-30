[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 492 · G1

`AMPEL360/LAYOUT-492`

A rejected · B rejected · C rejected

### G1 layout

`0011011110` from R01 to R10. Ribs present · R03, R04, R06, R07, R08, R09. Mass **161.311 g**. Cost index **192.225**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.56390824 | -0.01390824 | 235.65290 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.56390824 | 0.08609176 | 235.65290 | 2 | nominal stress, access |
| C | Rejected | 0.64849447 | -0.09849447 | 271.00084 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `161f382cc2e63d0e87080a8d24fea4adc69326541e0aca4696953f404f19e4b9`
- C · `282775d5d719dadc31743cd989a5590ffe89e35e1b5e79928f212efed57c9d35`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
