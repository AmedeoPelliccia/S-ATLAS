[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 330 · G1

`AMPEL360/LAYOUT-330`

A rejected · B rejected · C rejected

### G1 layout

`0101001010` from R01 to R10. Ribs present · R02, R04, R07, R09. Mass **155.214 g**. Cost index **149.762**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89871416 | -0.34871416 | 240.18103 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.89871416 | -0.24871416 | 240.18103 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.03352128 | -0.48352128 | 276.20818 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `19fac6b31bd69866a8fc1fe5ce000a8c6125794d0c036de61c0a9c978ddc5e85`
- C · `deb32a77b15701ff5d6c8d15b966f545a262beafe655b4638b049de2ae2cfb75`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
