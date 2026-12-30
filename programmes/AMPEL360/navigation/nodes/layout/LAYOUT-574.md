[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 574 · G1

`AMPEL360/LAYOUT-574`

A rejected · B rejected · C rejected

### G1 layout

`0111110001` from R01 to R10. Ribs present · R02, R03, R04, R05, R06, R10. Mass **164.837 g**. Cost index **191.517**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83337977 | -0.28337977 | 235.34809 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83337977 | -0.18337977 | 235.34809 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95838674 | -0.40838674 | 270.65030 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `912db31179d463762aa188040403433e1803700d4ee7aba305594dd90c496ef2`
- C · `8feb33374c74572fbb260ff877f37baa3142ddf1d442de6a117a40160065424f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
