[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 60 · G1

`AMPEL360/LAYOUT-60`

A rejected · B rejected · C rejected

### G1 layout

`0011110000` from R01 to R10. Ribs present · R03, R04, R05, R06. Mass **155.925 g**. Cost index **173.225**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.90955206 | -1.35955206 | 444.06111 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.90955206 | -1.25955206 | 444.06111 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.19598487 | -1.64598487 | 510.67028 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `35815da5a7f4f44b0dbe30548d1ce194a3f1b202d461ce242031d184eae9a16f`
- C · `ea33e73b0fb4a5db7c473240475d53aacd292ec76ecb5c1b0cce6d419ad11b4b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
