[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 218 · G1

`AMPEL360/LAYOUT-218`

A rejected · B rejected · C rejected

### G1 layout

`0101101100` from R01 to R10. Ribs present · R02, R04, R05, R07, R08. Mass **159.976 g**. Cost index **171.857**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87035900 | -0.32035900 | 296.58922 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87035900 | -0.22035900 | 296.58922 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00091284 | -0.45091284 | 341.07760 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8142c2388181bb90ac62a4fb735434a1c1e0c638101a8e055066c295998dcafd`
- C · `9121cbdf4869fbfc8a46dbd31f8da410687a39fc1dc40bf1d6108683d605caea`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
