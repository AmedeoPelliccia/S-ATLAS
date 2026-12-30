[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 669 · G1

`AMPEL360/LAYOUT-669`

A rejected · B rejected · C rejected

### G1 layout

`1011100101` from R01 to R10. Ribs present · R01, R03, R04, R05, R08, R10. Mass **162.333 g**. Cost index **201.889**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.49363793 | 0.05636207 | 91.90596 | 1 | access |
| B | Rejected | 0.49363793 | 0.15636207 | 91.90596 | 1 | access |
| C | Rejected | 0.56768362 | -0.01768362 | 105.69186 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8b6b0e3923b4863e61cee439305ca840a65ee958765bca5ed8ebb8a2ea08164f`
- C · `b8d624a0250d85040a419182cbea007676d6a6e57593591d8dd83be11f390acb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
