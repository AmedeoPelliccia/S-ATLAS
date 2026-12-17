[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 644 · G1

`AMPEL360/LAYOUT-644`

A rejected · B rejected · C rejected

### G1 layout

`0010000101` from R01 to R10. Ribs present · R03, R08, R10. Mass **150.701 g**. Cost index **134.828**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.00438209 | -0.45438209 | 243.03150 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.00438209 | -0.35438209 | 243.03150 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.15503940 | -0.60503940 | 279.48622 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `05e53496e2168ee223c2ac524198816b82f3e8620506b463c4ed29aaf8e8102a`
- C · `a4cddbd212e9b6390def4ebb57c7b922e77b78290b45fc05d6d8a48d369bea3e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
