[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 236 · G1

`AMPEL360/LAYOUT-236`

A rejected · B rejected · C rejected

### G1 layout

`0011011100` from R01 to R10. Ribs present · R03, R04, R06, R07, R08. Mass **159.382 g**. Cost index **176.471**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.96196875 | -0.41196875 | 295.78230 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.96196875 | -0.31196875 | 295.78230 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 1.10626406 | -0.55626406 | 340.14964 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e0c6d08cd8c036dd58f93c4be9b462b5e7c2f8c9d715ce06a057453bca4c8603`
- C · `b2584d70e840ece785c2c94a769ad857cf614a9964b9d1534da056c7828341b3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
