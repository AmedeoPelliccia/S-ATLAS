[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 314 · G1

`AMPEL360/LAYOUT-314`

A rejected · B rejected · C rejected

### G1 layout

`0101110010` from R01 to R10. Ribs present · R02, R04, R05, R06, R09. Mass **160.148 g**. Cost index **167.469**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.85567704 | -0.30567704 | 240.60324 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.85567704 | -0.20567704 | 240.60324 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.98402860 | -0.43402860 | 276.69373 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `308e09d381490ecac878fb25ab05674542e5408fe5fa99ec44e01ed0226748bd`
- C · `78455aa2e6fd0a49ca255e714ff63f508d4ca3846da195e8ff7b77ff5d24d1d8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
