[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 92 · G1

`AMPEL360/LAYOUT-92`

A rejected · B rejected · C rejected

### G1 layout

`0011101000` from R01 to R10. Ribs present · R03, R04, R05, R07. Mass **153.796 g**. Cost index **175.341**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.06940742 | -0.51940742 | 310.36239 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.06940742 | -0.41940742 | 310.36239 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.22981853 | -0.67981853 | 356.91675 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6d4272b90cdf4164ede1ae7c9fff4eb2b189b7146cc8cfb2e2aebd67ff2a0d7e`
- C · `a422970bee6ba37d7613af93a47db4d2909fae643c87f58aa2f88e37cc59611c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
