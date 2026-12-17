[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 686 · G1

`AMPEL360/LAYOUT-686`

A rejected · B rejected · C rejected

### G1 layout

`0111010101` from R01 to R10. Ribs present · R02, R03, R04, R06, R08, R10. Mass **165.919 g**. Cost index **171.720**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.49734774 | 0.05265226 | 88.83389 | 1 | access |
| B | Rejected | 0.49734774 | 0.15265226 | 88.83389 | 1 | access |
| C | Rejected | 0.57194990 | -0.02194990 | 102.15898 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8297470fad2051feba9b38ec1ddfff605b8b2b796d3794f1c4343cf72a62360b`
- C · `2a32f14fc30246451a5bb9bb9741c3fc6ef8832c3412c82b215308b238153902`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
