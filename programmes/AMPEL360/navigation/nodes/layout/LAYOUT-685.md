[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 685 · G1

`AMPEL360/LAYOUT-685`

A rejected · B rejected · C rejected

### G1 layout

`1011010101` from R01 to R10. Ribs present · R01, R03, R04, R06, R08, R10. Mass **164.032 g**. Cost index **187.494**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.50160915 | 0.04839085 | 93.40378 | 1 | access |
| B | Rejected | 0.50160915 | 0.14839085 | 93.40378 | 1 | access |
| C | Rejected | 0.57685053 | -0.02685053 | 107.41435 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c274906ceb3797053474de2ca11fbfcaaa02efd40c95ce07365390002e8c5714`
- C · `4ba5418f3e00e220f4ce4d18ad6e323fa262ecc4585fc0a81f1ed4254a46d050`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
