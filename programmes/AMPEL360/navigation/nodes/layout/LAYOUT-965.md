[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 965 · G1

`AMPEL360/LAYOUT-965`

A rejected · B rejected · C rejected

### G1 layout

`1010001111` from R01 to R10. Ribs present · R01, R03, R07, R08, R09, R10. Mass **158.700 g**. Cost index **204.028**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79298673 | -0.24298673 | 245.58947 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79298673 | -0.14298673 | 245.58947 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91193474 | -0.36193474 | 282.42789 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `62a92f2cd2a1af0fc9550cb0f1146699a84e68181c86107b9a16b7c1f295b825`
- C · `fd7f38fe51ae8d4e834f62b322a031de5208499410ba75c597ff57064ee0bf40`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
