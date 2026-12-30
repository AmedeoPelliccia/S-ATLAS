[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 759 · G1

`AMPEL360/LAYOUT-759`

A rejected · B rejected · C rejected

### G1 layout

`1110111101` from R01 to R10. Ribs present · R01, R02, R03, R05, R06, R07, R08, R10. Mass **169.661 g**. Cost index **240.653**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.43955330 | 0.11044670 | 72.58805 | 1 | access |
| B | Rejected | 0.43955330 | 0.21044670 | 72.58805 | 1 | access |
| C | Rejected | 0.50548629 | 0.04451371 | 83.47626 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c553d9524341079be457fe13f0f6dc7991b62bc092d06b6ad224263e21eb5010`
- C · `ce501ca1b1a05589d77843536a2eb2ed0030166c4261ebc7fc03e01e5f266541`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
