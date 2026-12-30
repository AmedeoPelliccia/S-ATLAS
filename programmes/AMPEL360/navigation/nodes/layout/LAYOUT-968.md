[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 968 · G1

`AMPEL360/LAYOUT-968`

A rejected · B rejected · C rejected

### G1 layout

`0001001111` from R01 to R10. Ribs present · R04, R07, R08, R09, R10. Mass **156.850 g**. Cost index **163.826**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87655311 | -0.32655311 | 241.79771 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87655311 | -0.22655311 | 241.79771 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00803608 | -0.45803608 | 278.06737 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f005e3dd3dc99166e268aa2a2ddfcf01e9b1fc0111d74aafbd7f5ef239c6aedb`
- C · `db9e8a76544637ab8a1a63b9629811966ab180ef567c9f3c392e7ebc51dfa86f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
