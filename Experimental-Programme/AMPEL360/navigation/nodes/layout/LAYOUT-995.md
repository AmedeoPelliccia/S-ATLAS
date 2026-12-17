[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 995 · G1

`AMPEL360/LAYOUT-995`

A rejected · B rejected · C rejected

### G1 layout

`1100011111` from R01 to R10. Ribs present · R01, R02, R06, R07, R08, R09, R10. Mass **165.497 g**. Cost index **205.946**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.72699930 | -0.17699930 | 232.89394 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.72699930 | -0.07699930 | 232.89394 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.83604920 | -0.28604920 | 267.82803 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d82fa7fcb35ac85e44dde7c9fb8c4a0f154c3e540f8e509d54746bf514bcdecd`
- C · `d176f3119b8263cf9a85712522e9e12389c3cb401ce3e53aa6b90549e6b23bc9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
