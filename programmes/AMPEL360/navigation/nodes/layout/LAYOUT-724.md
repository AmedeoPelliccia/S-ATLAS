[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 724 · G1

`AMPEL360/LAYOUT-724`

A rejected · B rejected · C rejected

### G1 layout

`0010101101` from R01 to R10. Ribs present · R03, R05, R07, R08, R10. Mass **155.881 g**. Cost index **180.196**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.63433211 | -0.08433211 | 249.24862 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.63433211 | 0.01566789 | 249.24862 | 1 | nominal stress, access |
| C | Rejected | 0.72948193 | -0.17948193 | 286.63591 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `73b4f2674f4c53d192f0aa4ce9afde65ae30381c1f24c076f863f9317bf11036`
- C · `f473a0e6f3f8ac188405470814df04895f63953e54d795cbff33a06509a1c2db`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
