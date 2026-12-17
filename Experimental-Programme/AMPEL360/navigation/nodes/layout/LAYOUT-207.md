[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 207 · G1

`AMPEL360/LAYOUT-207`

A rejected · B rejected · C rejected

### G1 layout

`1111001100` from R01 to R10. Ribs present · R01, R02, R03, R04, R07, R08. Mass **164.153 g**. Cost index **209.572**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.09347453 | -0.54347453 | 287.22267 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 1.09347453 | -0.44347453 | 287.22267 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 1.25749571 | -0.70749571 | 330.30607 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ac78864860cd5a6e8e2b68b066bf65711dd10ef60cd7c903b0f1a42ce0f2a74a`
- C · `f2a07dcbe4d8904622a098d50333bf5681fe183946de3dcada59a9ea83ecaa7f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
