[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 712 · G1

`AMPEL360/LAYOUT-712`

A rejected · B rejected · C rejected

### G1 layout

`0001001101` from R01 to R10. Ribs present · R04, R07, R08, R10. Mass **154.921 g**. Cost index **144.072**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.91339809 | -0.36339809 | 241.77989 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.91339809 | -0.26339809 | 241.77989 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.05040780 | -0.50040780 | 278.04687 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2ab50546730afacc46f2b85dc92fff6316d88cb2e79523da8561bf23bf2e1fe2`
- C · `0d9ed6074fe790bc5a774a629ba676c65468af35cf5f7620b28f5b8a7c2808df`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
