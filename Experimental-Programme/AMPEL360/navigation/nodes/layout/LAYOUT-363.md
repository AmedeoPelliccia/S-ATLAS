[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 363 · G1

`AMPEL360/LAYOUT-363`

A dominated · B dominated · C rejected

### G1 layout

`1101011010` from R01 to R10. Ribs present · R01, R02, R04, R06, R07, R09. Mass **163.412 g**. Cost index **193.091**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50382890 | 0.04617110 | 103.60592 | 0 | — |
| B | Dominated | 0.50382890 | 0.14617110 | 103.60592 | 0 | — |
| C | Rejected | 0.57940323 | -0.02940323 | 119.14681 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 39. Layout 870 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `00a51bd4dc2cfc9c62ffb79b3c50456f3a975c933ce87e02c0ff1dbab0cd49ac`
- C · `30e1b18fccd5795d5fd270eeffeac4b3172fd8a5feec02d95ff17ae23a76b53c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 870 · G1](LAYOUT-870.md) · `LAYOUT-870`
