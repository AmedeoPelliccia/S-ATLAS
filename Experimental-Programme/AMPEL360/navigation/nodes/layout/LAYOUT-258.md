[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 258 · G1

`AMPEL360/LAYOUT-258`

A rejected · B rejected · C rejected

### G1 layout

`0100000010` from R01 to R10. Ribs present · R02, R09. Mass **147.706 g**. Cost index **123.882**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.77092711 | -2.22092711 | 477.53440 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.77092711 | -2.12092711 | 477.53440 | 0 | tip deflection, nominal stress |
| C | Rejected | 3.18656618 | -2.63656618 | 549.16456 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `907ad1116189c965c2da36c2f3063f5db7d8e6d391d06e7f94e461dc4b734ad1`
- C · `f2a4b4a7a84b9ccd29325f81d62e664e6df953e150ef1cc824148c1497a66536`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
