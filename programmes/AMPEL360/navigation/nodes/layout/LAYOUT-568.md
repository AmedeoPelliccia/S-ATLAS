[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 568 · G1

`AMPEL360/LAYOUT-568`

A rejected · B rejected · C rejected

### G1 layout

`0001110001` from R01 to R10. Ribs present · R04, R05, R06, R10. Mass **155.969 g**. Cost index **148.753**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.99558779 | -0.44558779 | 248.36863 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.99558779 | -0.34558779 | 248.36863 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.14492595 | -0.59492595 | 285.62392 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `62f36183cdeb077036f9f3ffa3394c431303efca7e2c6e799ed415475a8f6325`
- C · `04520f0c1fd69906212b32714ca33acf7ccd5819d4772a87c326eadb02219870`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
