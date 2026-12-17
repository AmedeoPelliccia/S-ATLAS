[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 88 · G1

`AMPEL360/LAYOUT-88`

A rejected · B rejected · C rejected

### G1 layout

`0001101000` from R01 to R10. Ribs present · R04, R05, R07. Mass **150.508 g**. Cost index **148.204**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.10144197 | -0.55144197 | 310.48746 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.10144197 | -0.45144197 | 310.48746 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.26665827 | -0.71665827 | 357.06058 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `daac4174939de620348b921687581be8c8129e4babaf8142b15dfdf13db3bbc1`
- C · `1a96f17b19912848bc5dd60118641d8b787639b69572c0ac004e8c7f8b8135e6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
