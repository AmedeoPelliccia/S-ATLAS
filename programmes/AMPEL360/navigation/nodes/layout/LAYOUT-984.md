[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 984 · G1

`AMPEL360/LAYOUT-984`

A rejected · B rejected · C rejected

### G1 layout

`0001101111` from R01 to R10. Ribs present · R04, R05, R07, R08, R09, R10. Mass **159.655 g**. Cost index **188.649**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.56733453 | -0.01733453 | 247.22087 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.56733453 | 0.08266547 | 247.22087 | 1 | nominal stress, access |
| C | Rejected | 0.65243471 | -0.10243471 | 284.30400 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2ab9a16735812a63c62f3c660f236075beaffb130ff736da502f99ced27cf45f`
- C · `d42fccb0f0fe1bd28e38e00535ab837f18962f8df89ef9135213f9fe176fa62c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
