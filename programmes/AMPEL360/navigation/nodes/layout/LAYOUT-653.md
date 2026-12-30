[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 653 · G1

`AMPEL360/LAYOUT-653`

A rejected · B rejected · C rejected

### G1 layout

`1011000101` from R01 to R10. Ribs present · R01, R03, R04, R08, R10. Mass **159.528 g**. Cost index **177.066**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82889367 | -0.27889367 | 232.56821 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.82889367 | -0.17889367 | 232.56821 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95322772 | -0.40322772 | 267.45344 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `99982e73c90b76ec9a9457bdb50dac92acab1219b24aec517392d4dfe37dd713`
- C · `d52753fb0ff838191378c0b405f8fdc4ec6b0e4f75fd8040031244c3d283f3ef`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
