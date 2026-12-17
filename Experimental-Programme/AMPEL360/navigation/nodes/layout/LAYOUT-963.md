[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 963 · G1

`AMPEL360/LAYOUT-963`

A rejected · B rejected · C rejected

### G1 layout

`1100001111` from R01 to R10. Ribs present · R01, R02, R07, R08, R09, R10. Mass **160.993 g**. Cost index **195.518**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.50129476 | -0.95129476 | 342.64185 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.50129476 | -0.85129476 | 342.64185 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.72648898 | -1.17648898 | 394.03813 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d64e8716ad3c1a1aa7dd205d76fda4039f7a2aaf4f13f96d3165b8c78d596986`
- C · `c31b113a3557f0af8e0f9438d6e0fbd8aa03984763568c1b642b042da58586c3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
