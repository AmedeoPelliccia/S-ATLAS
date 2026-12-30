[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 876 · G1

`AMPEL360/LAYOUT-876`

A rejected · B rejected · C rejected

### G1 layout

`0011011011` from R01 to R10. Ribs present · R03, R04, R06, R07, R09, R10. Mass **160.756 g**. Cost index **190.864**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.56734426 | -0.01734426 | 236.16102 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.56734426 | 0.08265574 | 236.16102 | 1 | nominal stress, access |
| C | Rejected | 0.65244590 | -0.10244590 | 271.58517 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cda1aad0b45742d58afa3879f83d41cae5f8e0fa522ed0ceae3e6180fdeeff4d`
- C · `3c98d33c31e98023298fd7450c044a18dd7f1c4e350ad8329e0ef94a7e9406cd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
