[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/wd07-21-50/README.md)

# WD07 · Rule and quantity checks

`AMPEL360/WD07-CASE`

Compare signed receipts, rule findings and quantitative results in 70 cases.

[Open the full document](../../../demonstrators/wd07-21-50/README.md)

## Outgoing relationships

- This node → extends the checks in → [WD06 · Retrospective checks](WD06-CASE.md) · `WD06-CASE`
- This node → applies → [Technical specification · WD07](../../../../../System-of-Systems/navigation/nodes/doc/WD07.md) · `WD07`
- This node → uses → [L-BREX 0.7 · Interpreter](../../../../../System-of-Systems/navigation/nodes/core/ENGINE07.md) · `ENGINE07`
- This node → derives facts through → [WD07 · Evidence selectors](WD07-SELECTORS.md) · `WD07-SELECTORS`
- This node → compares quantities from → [WD07 · Deflection study](WD07-STATIC.md) · `WD07-STATIC`
- This node → can be compared with the earlier archive using → [WD07 · Compare the archive](../reference/WD07-ARCHIVE.md) · `WD07-ARCHIVE`

## Incoming relationships

- [21-50 · Reproduction guide](STUDIES.md) → explains how to reproduce → This node · `STUDIES`
- [WD08 · Receiving tasks](WD08-CASE.md) → uses the evidence from → This node · `WD08-CASE`
