[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 962 · G1

`AMPEL360/LAYOUT-962`

A rejected · B rejected · C rejected

### G1 layout

`0100001111` from R01 to R10. Ribs present · R02, R07, R08, R09, R10. Mass **157.299 g**. Cost index **165.117**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.55295629 | -1.00295629 | 349.54220 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.55295629 | -0.90295629 | 349.54220 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.78589973 | -1.23589973 | 401.97353 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `814e534282bbd3b7d312502bcf2533ce48d13f6f898959650171a37d1702724a`
- C · `324079560f1ce02e96a3c33c593ff45397b053bc4e1558d6321aaf20a1619f64`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
