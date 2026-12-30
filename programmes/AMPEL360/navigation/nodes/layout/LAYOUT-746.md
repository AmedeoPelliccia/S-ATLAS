[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 746 · G1

`AMPEL360/LAYOUT-746`

A rejected · B rejected · C rejected

### G1 layout

`0101011101` from R01 to R10. Ribs present · R02, R04, R06, R07, R08, R10. Mass **165.006 g**. Cost index **165.127**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48585563 | 0.06414437 | 90.55220 | 1 | access |
| B | Rejected | 0.48585563 | 0.16414437 | 90.55220 | 1 | access |
| C | Rejected | 0.55873398 | -0.00873398 | 104.13503 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `46917f2690ab19efd7cca9d314ef6d5de1623d4dbd6a79615ea6425e1ffe8cdd`
- C · `d9c36dda97c5f3b4345434eeaeb1a128998f5b7b3ec4c890c4f2c1ce8ed61808`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
