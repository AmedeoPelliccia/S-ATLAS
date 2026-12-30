[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 78 · G1

`AMPEL360/LAYOUT-78`

A rejected · B rejected · C rejected

### G1 layout

`0111001000` from R01 to R10. Ribs present · R02, R03, R04, R07. Mass **156.572 g**. Cost index **166.145**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.24293553 | -0.69293553 | 302.84442 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.24293553 | -0.59293553 | 302.84442 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.42937586 | -0.87937586 | 348.27108 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6e4ce2e40e2030012baeec501de93dc5d10ff96fee3963bfcef6a75895fcb26d`
- C · `3a0d91584d9ec531fb0442eb92dd2cacfc6d2952f14bc7cea410879f53af74f5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
