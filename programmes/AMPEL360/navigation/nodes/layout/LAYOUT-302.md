[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 302 · G1

`AMPEL360/LAYOUT-302`

A rejected · B rejected · C rejected

### G1 layout

`0111010010` from R01 to R10. Ribs present · R02, R03, R04, R06, R09. Mass **160.630 g**. Cost index **173.283**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88254531 | -0.33254531 | 243.42653 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88254531 | -0.23254531 | 243.42653 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.01492710 | -0.46492710 | 279.94051 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a923a8c49df2d5499b19c9d0eaf233a22a506ce74ae78337ea0919b609669338`
- C · `9d7eb7154c2f2616952461585dfbaf6191c8e78a09ef9110fe5bb984cd6f0cdd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
