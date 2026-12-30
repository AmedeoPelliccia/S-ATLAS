[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 357 · G1

`AMPEL360/LAYOUT-357`

A on the front · B on the front · C rejected

### G1 layout

`1010011010` from R01 to R10. Ribs present · R01, R03, R06, R07, R09. Mass **155.986 g**. Cost index **192.264**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.52047851 | 0.02952149 | 104.02205 | 0 | — |
| B | On the front | 0.52047851 | 0.12952149 | 104.02205 | 0 | — |
| C | Rejected | 0.59855029 | -0.04855029 | 119.62536 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.056719896380597]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `f7cc8edc802c30cb3207506b29e53d2a0d03df41571e8981e3cfef93518101a8`
- C · `72d46dbbaf46e9a3d91a340afa48fc76cf9cadb067260a01b937c46526a636b1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
