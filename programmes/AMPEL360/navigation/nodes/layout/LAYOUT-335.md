[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 335 · G1

`AMPEL360/LAYOUT-335`

A rejected · B rejected · C rejected

### G1 layout

`1111001010` from R01 to R10. Ribs present · R01, R02, R03, R04, R07, R09. Mass **162.196 g**. Cost index **212.300**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83413647 | -0.28413647 | 240.08983 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83413647 | -0.18413647 | 240.08983 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95925694 | -0.40925694 | 276.10330 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `1617c861f66d6df8e59ba2428a428611a2c2826c391c31044b93d672d0e8010c`
- C · `090c9e4d2b60dc54e70fe8910693dbc29d4683d4f37f78450e652def7a16982c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
