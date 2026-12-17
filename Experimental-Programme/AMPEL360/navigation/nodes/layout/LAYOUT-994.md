[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 994 · G1

`AMPEL360/LAYOUT-994`

A rejected · B rejected · C rejected

### G1 layout

`0100011111` from R01 to R10. Ribs present · R02, R06, R07, R08, R09, R10. Mass **161.803 g**. Cost index **175.545**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.76588956 | -0.21588956 | 235.90815 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.76588956 | -0.11588956 | 235.90815 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.88077299 | -0.33077299 | 271.29437 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d50604fbc606540a1b5a6353d2374995aac70bfee94acfb9875a0b820b314460`
- C · `9bb366a25ffcc3a0f48d33d11cd63dea7eb78956625148a213bcfabeab0e7a13`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
