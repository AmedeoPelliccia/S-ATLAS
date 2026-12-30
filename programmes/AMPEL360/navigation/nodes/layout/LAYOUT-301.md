[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 301 · G1

`AMPEL360/LAYOUT-301`

A rejected · B rejected · C rejected

### G1 layout

`1011010010` from R01 to R10. Ribs present · R01, R03, R04, R06, R09. Mass **158.744 g**. Cost index **189.056**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88715920 | -0.33715920 | 243.28732 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88715920 | -0.23715920 | 243.28732 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02023308 | -0.47023308 | 279.78042 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c741c038503127d7b8b6c8397312713e11be550a8e8616bb19132ea9ce2498d5`
- C · `213c7ddf4c9e916a618cf17f24de64942bfcde6ce5c071af8b7629c0edb3be4e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
