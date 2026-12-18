[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/wd08-21-50/README.md)

# WD08 · Receiving tasks

`AMPEL360/WD08-CASE`

Compare the criteria in events 004 and 009 and reproduce selective policy replay.

[Open the full document](../../../demonstrators/wd08-21-50/README.md)

## Outgoing relationships

- This node → uses the evidence from → [WD07 · Rule and quantity checks](WD07-CASE.md) · `WD07-CASE`
- This node → tests a prerequisite from → [Lifecycle modules and APIs](../../../../../System-of-Systems/navigation/nodes/doc/WD08-API.md) · `WD08-API`
- This node → tests selective replay from → [Lifecycle rules checker](../../../../../System-of-Systems/navigation/nodes/doc/WD08-CHECKER.md) · `WD08-CHECKER`
- This node → reads the prediction criterion from → [WD05 · 07 · ANA → VER · ACCEPTED](../event/EVT-2150-004.md) · `EVT-2150-004`
- This node → reads the coverage criterion from → [WD05 · 08 · REQ → VER · ACCEPTED](../event/EVT-2150-009.md) · `EVT-2150-009`
- This node → examines coverage in → [WD08 · Verification coverage](WD08-RECEIVER.md) · `WD08-RECEIVER`
- This node → examines uncertainty in → [WD08 · Deflection margin](WD08-QUANTITIES.md) · `WD08-QUANTITIES`

## Incoming relationships

- [21-50 · Reproduction guide](STUDIES.md) → explains how to reproduce → This node · `STUDIES`
