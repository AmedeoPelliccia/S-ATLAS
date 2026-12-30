[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 61 · G1

`AMPEL360/LAYOUT-61`

A rejected · B rejected · C rejected

### G1 layout

`1011110000` from R01 to R10. Ribs present · R01, R03, R04, R05, R06. Mass **159.620 g**. Cost index **202.126**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.77983206 | -1.22983206 | 443.09391 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.77983206 | -1.12983206 | 443.09391 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.04680687 | -1.49680687 | 509.55799 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b73d55c1bfaa6468201273dbb277323f9bec090526aeb0b3d335471d755a5bad`
- C · `a95e314b08cc3eb4f02a02595c0de62a10dadf49b86ab88516cc53099676bbcb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
