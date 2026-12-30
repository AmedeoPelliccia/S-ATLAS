[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 480 · G1

`AMPEL360/LAYOUT-480`

A rejected · B rejected · C rejected

### G1 layout

`0000011110` from R01 to R10. Ribs present · R06, R07, R08, R09. Mass **152.891 g**. Cost index **153.252**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.24028386 | -0.69028386 | 322.56171 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.24028386 | -0.59028386 | 322.56171 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.42632644 | -0.87632644 | 370.94596 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ec0a6cd765867955927814d863ebfcc91d426c3096f2a743fbe3e216a04d41d4`
- C · `628ea015b0fc66028f20ea82c0a815f31699654657411bb99f9bfe9dba983b5c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
