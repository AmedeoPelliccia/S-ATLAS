[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 237 · G1

`AMPEL360/LAYOUT-237`

A rejected · B rejected · C rejected

### G1 layout

`1011011100` from R01 to R10. Ribs present · R01, R03, R04, R06, R07, R08. Mass **163.076 g**. Cost index **205.373**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84494722 | -0.29494722 | 295.94941 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.84494722 | -0.19494722 | 295.94941 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.97168931 | -0.42168931 | 340.34182 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8844cd576188c91154bd561b919c31ab19ab5059dc81817ee668da04a1480ba6`
- C · `05aaed1c8e33509b64fcf946bca404623ead3b157646401b0c999a5bce5d0360`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
