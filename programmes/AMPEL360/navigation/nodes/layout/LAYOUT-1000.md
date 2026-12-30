[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1000 · G1

`AMPEL360/LAYOUT-1000`

A rejected · B rejected · C rejected

### G1 layout

`0001011111` from R01 to R10. Ribs present · R04, R06, R07, R08, R09, R10. Mass **161.355 g**. Cost index **174.254**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.57606726 | -0.02606726 | 246.74900 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.57606726 | 0.07393274 | 246.74900 | 1 | nominal stress, access |
| C | Rejected | 0.66247734 | -0.11247734 | 283.76136 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b45ba623d95c8c5ebcde996d96fbe058bd5558ad86e73affdfccae2c07c28e34`
- C · `e4c47f035c9cfb018126df8de3b701eacc1da931e0d94011569f01faffafc415`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
