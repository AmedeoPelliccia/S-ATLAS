[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 636 · G1

`AMPEL360/LAYOUT-636`

A rejected · B rejected · C rejected

### G1 layout

`0011111001` from R01 to R10. Ribs present · R03, R04, R05, R06, R07, R10. Mass **161.632 g**. Cost index **199.934**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.58579347 | -0.03579347 | 236.85842 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.58579347 | 0.06420653 | 236.85842 | 1 | nominal stress, access |
| C | Rejected | 0.67366249 | -0.12366249 | 272.38718 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4184784c392a6155cdfbb9514614ab20236415ef5304817100e08c94f7d21d1e`
- C · `ead6b749a0fee1a85af3436cf6ade66c4e309cd94bf7dfd1760be825fb7b6e67`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
