[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 655 · G1

`AMPEL360/LAYOUT-655`

A rejected · B rejected · C rejected

### G1 layout

`1111000101` from R01 to R10. Ribs present · R01, R02, R03, R04, R08, R10. Mass **165.109 g**. Cost index **194.194**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81657039 | -0.26657039 | 233.43540 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81657039 | -0.16657039 | 233.43540 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.93905595 | -0.38905595 | 268.45072 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0cc90ace6f0b97b513c8d55ae43a282ed4bd8f5a07cdf62538ddefc9bc198e6a`
- C · `3c5d5a4bb1ce40e09ed79cf23e0bf4ab31b35802c499ea3e053b0380b1ad4b58`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
