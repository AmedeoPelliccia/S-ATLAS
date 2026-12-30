[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 999 · G1

`AMPEL360/LAYOUT-999`

A rejected · B rejected · C rejected

### G1 layout

`1110011111` from R01 to R10. Ribs present · R01, R02, R03, R06, R07, R08, R09, R10. Mass **168.785 g**. Cost index **234.083**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.41939550 | 0.13060450 | 73.68825 | 1 | access |
| B | Rejected | 0.41939550 | 0.23060450 | 73.68825 | 1 | access |
| C | Rejected | 0.48230483 | 0.06769517 | 84.74149 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4aa095c3cd645bf0678754fac2f2df5d92782bf2b23271ec8a0548ceb3cb2e6c`
- C · `9eb5420f9cba129238897429ff43204fce496a042891877dbed23e238a646fa1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
