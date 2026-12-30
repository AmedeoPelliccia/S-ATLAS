[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 727 · G1

`AMPEL360/LAYOUT-727`

A rejected · B rejected · C rejected

### G1 layout

`1110101101` from R01 to R10. Ribs present · R01, R02, R03, R05, R07, R08, R10. Mass **165.156 g**. Cost index **223.725**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47857940 | 0.07142060 | 72.33824 | 1 | access |
| B | Rejected | 0.47857940 | 0.17142060 | 72.33824 | 1 | access |
| C | Rejected | 0.55036631 | -0.00036631 | 83.18898 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `1f96cfa77d746dbc762bbaad9db213798b23225249227b8d47b8c8b623a52e14`
- C · `1c60bbdb567dcef47ef127fe1632a7ed3935a4238a3d17fc19a5d6c34de278f6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
