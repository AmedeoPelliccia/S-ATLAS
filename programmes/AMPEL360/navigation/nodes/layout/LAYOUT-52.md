[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 52 · G1

`AMPEL360/LAYOUT-52`

A rejected · B rejected · C rejected

### G1 layout

`0010110000` from R01 to R10. Ribs present · R03, R05, R06. Mass **150.793 g**. Cost index **157.388**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.94846530 | -1.39846530 | 443.47962 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.94846530 | -1.29846530 | 443.47962 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.24073510 | -1.69073510 | 510.00157 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ccfc62b09973c6d8214102552cc4e919f3e486036ff86f87b4d496d414d28223`
- C · `945cecb471a82e196faf9f305320cb55ca23eeb9a62e8d16293bab3284e3797b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
