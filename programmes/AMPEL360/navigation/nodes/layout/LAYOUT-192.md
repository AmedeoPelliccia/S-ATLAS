[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 192 · G1

`AMPEL360/LAYOUT-192`

A rejected · B rejected · C rejected

### G1 layout

`0000001100` from R01 to R10. Ribs present · R07, R08. Mass **146.457 g**. Cost index **127.070**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.50805862 | -1.95805862 | 398.22595 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.50805862 | -1.85805862 | 398.22595 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.88426742 | -2.33426742 | 457.95984 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `feb17a4a526b05b8b51a0c60421e04db05d47c875e7f20b99a30f4f7dc170cf8`
- C · `0604799eba79ce817c70d61d43932c281fbda6a7c858d48b6967ecfa86245bb0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
