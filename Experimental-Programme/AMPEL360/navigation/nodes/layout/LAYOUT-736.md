[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 736 · G1

`AMPEL360/LAYOUT-736`

A rejected · B rejected · C rejected

### G1 layout

`0000011101` from R01 to R10. Ribs present · R06, R07, R08, R10. Mass **154.293 g**. Cost index **145.163**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.24795226 | -0.69795226 | 322.62330 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.24795226 | -0.59795226 | 322.62330 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.43514510 | -0.88514510 | 371.01680 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b91ea0262ab6ab9aef6244f9009661de3a484230f965aee42059b025ea83dafa`
- C · `ea23ccc9beba94217472f9c9ccefb0edfe84a35fb4cca35f2ef5732d197cfa64`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
