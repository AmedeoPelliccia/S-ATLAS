[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 938 · G1

`AMPEL360/LAYOUT-938`

A dominated · B dominated · C rejected

### G1 layout

`0101010111` from R01 to R10. Ribs present · R02, R04, R06, R08, R09, R10. Mass **164.560 g**. Cost index **159.337**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48257402 | 0.06742598 | 90.48765 | 0 | — |
| B | Dominated | 0.48257402 | 0.16742598 | 90.48765 | 0 | — |
| C | Rejected | 0.55496013 | -0.00496013 | 104.06080 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0754663053642006, 1.1397215236931912]`. Number of layouts that dominate this candidate in A · 6. Layout 426 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `48ef2a49eaaeee7cd3790ca3012c65343260111a602353f56be60e46e1047903`
- C · `089f3b7bef3b6341dda2e4abf2af244755e5505e8f6ae8113b81577b0535192d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 426 · G1](LAYOUT-426.md) · `LAYOUT-426`

## Incoming relationships

- [Bracket 698 · G1](LAYOUT-698.md) → has as its last dominating layout → This node · `LAYOUT-698`
