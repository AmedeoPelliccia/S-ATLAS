[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 630 · G1

`AMPEL360/LAYOUT-630`

A dominated · B dominated · C rejected

### G1 layout

`0110111001` from R01 to R10. Ribs present · R02, R03, R05, R06, R07, R10. Mass **162.080 g**. Cost index **197.225**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48316218 | 0.06683782 | 86.70944 | 0 | — |
| B | Dominated | 0.48316218 | 0.16683782 | 86.70944 | 0 | — |
| C | Rejected | 0.55563651 | -0.00563651 | 99.71585 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 36. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `bf8b914d57148df0a7ee3a611aa53bb08801a83aba42a6354d74ac823e8795d7`
- C · `8849f0ab7fe8a7b30e025da032b5fb5bf62147835ba77bb98b126272495d6040`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
