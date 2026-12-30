[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 622 · G1

`AMPEL360/LAYOUT-622`

A rejected · B rejected · C rejected

### G1 layout

`0111011001` from R01 to R10. Ribs present · R02, R03, R04, R06, R07, R10. Mass **164.408 g**. Cost index **186.738**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48154064 | 0.06845936 | 90.08105 | 1 | access |
| B | Rejected | 0.48154064 | 0.16845936 | 90.08105 | 1 | access |
| C | Rejected | 0.55377174 | -0.00377174 | 103.59321 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `dd800d21eecbde54ba0846c922df29e122805ee2e1d5d2148d64be5bd40e1b5b`
- C · `e4ff5d4423fa74ce54a6ad8731d244761c0600bb1b1c7e54404452ef8e1d502f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
