[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 872 · G1

`AMPEL360/LAYOUT-872`

A rejected · B rejected · C rejected

### G1 layout

`0001011011` from R01 to R10. Ribs present · R04, R06, R07, R09, R10. Mass **157.468 g**. Cost index **161.227**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61147083 | -0.06147083 | 246.72177 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.61147083 | 0.03852917 | 246.72177 | 0 | nominal stress |
| C | Rejected | 0.70319146 | -0.15319146 | 283.73004 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `664e050b3b565f10d0c950d8ec5f6408ff5ad72d75d1ef67421a01681b9bd5cb`
- C · `500c4405c271d477470bab52517e497b98b773db607f54346a3d5e45dec436c5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
