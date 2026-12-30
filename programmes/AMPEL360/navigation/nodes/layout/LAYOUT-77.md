[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 77 · G1

`AMPEL360/LAYOUT-77`

A rejected · B rejected · C rejected

### G1 layout

`1011001000` from R01 to R10. Ribs present · R01, R03, R04, R07. Mass **154.685 g**. Cost index **181.918**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.24496469 | -0.69496469 | 302.82797 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.24496469 | -0.59496469 | 302.82797 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.43170939 | -0.88170939 | 348.25216 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8cc94e99ee258b27837461871631fe04722d7c22ef15194b924478317b32d3db`
- C · `5709c63172ac7cae7e88684d80b9219b7eb97e1512bd7e0d80628445f1c76f89`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
