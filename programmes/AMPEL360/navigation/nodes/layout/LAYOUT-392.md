[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 392 · G1

`AMPEL360/LAYOUT-392`

A rejected · B rejected · C rejected

### G1 layout

`0001000110` from R01 to R10. Ribs present · R04, R08, R09. Mass **151.144 g**. Cost index **131.616**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.95819908 | -0.40819908 | 241.92290 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.95819908 | -0.30819908 | 241.92290 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.10192894 | -0.55192894 | 278.21133 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `65cccf96c3e7ef4cd2c729c3dd0cff88f19b7613b337e56db66a38a059c3c288`
- C · `44cd73e52190e6f89f80e0c3274f9047f35fd1b35a8c9cca46fefe370be0e2b9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
