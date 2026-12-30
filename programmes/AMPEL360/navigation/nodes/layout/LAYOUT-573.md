[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 573 · G1

`AMPEL360/LAYOUT-573`

A rejected · B rejected · C rejected

### G1 layout

`1011110001` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R10. Mass **162.951 g**. Cost index **207.291**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83666499 | -0.28666499 | 235.61806 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83666499 | -0.18666499 | 235.61806 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.96216474 | -0.41216474 | 270.96077 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `807d54bf8743e6ad802e54a2527e3d937815daa48bbeee59cc4f7b00e1c54d18`
- C · `8213322103bfee84729224813324e34c776500d8c88cf2add5881ff6f2ef864e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
