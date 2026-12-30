[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 317 · G1

`AMPEL360/LAYOUT-317`

A rejected · B rejected · C rejected

### G1 layout

`1011110010` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R09. Mass **161.549 g**. Cost index **215.380**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83488144 | -0.28488144 | 240.54636 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83488144 | -0.18488144 | 240.54636 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.96011365 | -0.41011365 | 276.62832 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3547a3c321febd6d46512c1ccc7727da447bac39e9c1c8c7eadc534aff384b24`
- C · `0c262c7ec982c5e051a19b1dfe0b7709bb81b41fead253877c268688bbc1e669`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
