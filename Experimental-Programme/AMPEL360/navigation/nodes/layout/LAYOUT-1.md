[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1 · G1

`AMPEL360/LAYOUT-1`

A rejected · B rejected · C rejected

### G1 layout

`1000000000` from R01 to R10. Ribs present · R01. Mass **143.890 g**. Cost index **126.401**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 4.03852250 | -3.48852250 | 562.51425 | 0 | tip deflection, nominal stress |
| B | Rejected | 4.03852250 | -3.38852250 | 562.51425 | 0 | tip deflection, nominal stress |
| C | Rejected | 4.64430087 | -4.09430087 | 646.89138 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `237b454c78e05f8b6377fde706344d1cbed0864205bc0583b52a73ec298c270d`
- C · `83e277230bdac13ed06efbc4ddc5b599f25852cca365224c9fc6b02590d0cd52`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
