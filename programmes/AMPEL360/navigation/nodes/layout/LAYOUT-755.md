[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 755 · G1

`AMPEL360/LAYOUT-755`

A rejected · B rejected · C rejected

### G1 layout

`1100111101` from R01 to R10. Ribs present · R01, R02, R05, R06, R07, R08, R10. Mass **166.373 g**. Cost index **212.516**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.72002585 | -0.17002585 | 231.33272 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.72002585 | -0.07002585 | 231.33272 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.82802972 | -0.27802972 | 266.03263 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b3fa6abf2be77bb94f1d37415fb7f8e33ace827490af0b5ab65707c27a6dffff`
- C · `a772fcd552e1486a5a3f99d037f8353618cea767c08bfdb87f8e89cb9b219c33`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
