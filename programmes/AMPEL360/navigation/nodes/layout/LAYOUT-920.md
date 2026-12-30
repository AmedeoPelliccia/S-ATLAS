[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 920 · G1

`AMPEL360/LAYOUT-920`

A rejected · B rejected · C rejected

### G1 layout

`0001100111` from R01 to R10. Ribs present · R04, R05, R08, R09, R10. Mass **157.280 g**. Cost index **165.605**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59271361 | -0.04271361 | 247.46590 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.59271361 | 0.05728639 | 247.46590 | 0 | nominal stress |
| C | Rejected | 0.68162065 | -0.13162065 | 284.58578 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `1f864539729be9b14b0c8827c525c17bafa262c89104db807d229ad8a97ee93d`
- C · `deac61320a43773ee1c201e556cebadef9c2ca5752ccc383fa18fb84fbc5c887`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
