[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 845 · G1

`AMPEL360/LAYOUT-845`

A rejected · B rejected · C rejected

### G1 layout

`1011001011` from R01 to R10. Ribs present · R01, R03, R04, R07, R09, R10. Mass **159.946 g**. Cost index **206.838**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80466444 | -0.25466444 | 242.65885 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80466444 | -0.15466444 | 242.65885 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92536410 | -0.37536410 | 279.05768 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `7bdc5146eb2f87e3daa8b63a3bba8adee2b3c0a80388da85d336db3d84ba3411`
- C · `03f76b618aaec44c3e6aa2ea71515770f1ac0b787d1e145b75cc85639866ed84`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
