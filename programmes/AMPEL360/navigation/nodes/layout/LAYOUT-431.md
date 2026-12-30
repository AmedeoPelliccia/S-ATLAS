[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 431 · G1

`AMPEL360/LAYOUT-431`

A rejected · B rejected · C rejected

### G1 layout

`1111010110` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R08, R09. Mass **168.211 g**. Cost index **215.210**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46337623 | 0.08662377 | 98.77998 | 1 | access |
| B | Rejected | 0.46337623 | 0.18662377 | 98.77998 | 1 | access |
| C | Rejected | 0.53288267 | 0.01711733 | 113.59697 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `594ff5b28b63d34b5d30dc32b913c9a71644947890c03bb22e9fa1c15121195b`
- C · `985e63a8ce0dce63674cb088d4acffa5693ab54ab3e0f28d8d4e37e6514c2e9b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
