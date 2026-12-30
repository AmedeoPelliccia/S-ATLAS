[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 426 · G1

`AMPEL360/LAYOUT-426`

A on the front · B on the front · C rejected

### G1 layout

`0101010110` from R01 to R10. Ribs present · R02, R04, R06, R08, R09. Mass **161.229 g**. Cost index **150.172**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.51140607 | 0.03859393 | 98.76190 | 0 | — |
| B | On the front | 0.51140607 | 0.13859393 | 98.76190 | 0 | — |
| C | Rejected | 0.58811698 | -0.03811698 | 113.57619 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0754663053642006]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `b9ec0898ca7823d1a1a303b5f6b9f9ae85ffeed6e949bd0e1f6150b567c588a5`
- C · `518513697a35a317bc9ff4b86358ed7434d343eac5a33eeeeb7945426396afd1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 938 · G1](LAYOUT-938.md) → has as its last dominating layout → This node · `LAYOUT-938`
