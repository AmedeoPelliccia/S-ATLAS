[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 343 · G1

`AMPEL360/LAYOUT-343`

A dominated · B dominated · C rejected

### G1 layout

`1110101010` from R01 to R10. Ribs present · R01, R02, R03, R05, R07, R09. Mass **159.868 g**. Cost index **216.287**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.53093919 | 0.01906081 | 103.10399 | 0 | — |
| B | Dominated | 0.53093919 | 0.11906081 | 103.10399 | 0 | — |
| C | Rejected | 0.61058006 | -0.06058006 | 118.56959 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 31. Layout 869 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `1db9ca59821c68bf94f5788515db7376bd9b82d1de9b299846f121f4a4120a6d`
- C · `88ef3a57a08770ea66836494c159bcfb2717307432bae862cee720c6fa723159`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
