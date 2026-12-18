[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/wd05-21-50/README.md)

# WD05 · Cooling pack bracket

`AMPEL360/WD05-CASE`

Replay the signed handoffs in the 21-50 study.

[Open the full document](../../../demonstrators/wd05-21-50/README.md)

## Outgoing relationships

- This node → applies → [Technical specification · WD05](../../../../../System-of-Systems/navigation/nodes/doc/WD05.md) · `WD05`
- This node → is documented in → [WD05 · Application note](WD05-NOTE.md) · `WD05-NOTE`
- This node → delivers files described in → [WD05 · Payload guide](WD05-PAYLOADS.md) · `WD05-PAYLOADS`
- This node → records → [WD05 · 01 · CPT → REQ · ACCEPTED](../event/EVT-2150-005.md) · `EVT-2150-005`
- This node → records → [WD05 · 02 · REQ → ARC · ACCEPTED](../event/EVT-2150-006.md) · `EVT-2150-006`
- This node → records → [WD05 · 03 · ARC → DES · ACCEPTED](../event/EVT-2150-007.md) · `EVT-2150-007`
- This node → records → [WD05 · 04 · DES → ANA · HELD](../event/EVT-2150-001.md) · `EVT-2150-001`
- This node → records → [WD05 · 05 · DES → ANA · ACCEPTED](../event/EVT-2150-002.md) · `EVT-2150-002`
- This node → records → [WD05 · 06 · DES → ANA · ACCEPTED](../event/EVT-2150-008.md) · `EVT-2150-008`
- This node → records → [WD05 · 07 · ANA → VER · ACCEPTED](../event/EVT-2150-004.md) · `EVT-2150-004`
- This node → records → [WD05 · 08 · REQ → VER · ACCEPTED](../event/EVT-2150-009.md) · `EVT-2150-009`
- This node → records → [WD05 · 09 · VER → CMP · ACCEPTED](../event/EVT-2150-010.md) · `EVT-2150-010`
- This node → records → [WD05 · 10 · CMP → REL · ACCEPTED](../event/EVT-2150-011.md) · `EVT-2150-011`
- This node → records → [WD05 · 11 · REL → MFG · ACCEPTED](../event/EVT-2150-012.md) · `EVT-2150-012`
- This node → records → [WD05 · 12 · MFG → PRD · ACCEPTED](../event/EVT-2150-013.md) · `EVT-2150-013`
- This node → records → [WD05 · 13 · MFG → FAL · ACCEPTED](../event/EVT-2150-014.md) · `EVT-2150-014`
- This node → records → [WD05 · 14 · PRD → FAL · ACCEPTED](../event/EVT-2150-015.md) · `EVT-2150-015`
- This node → records → [WD05 · 15 · FAL → PUB · ACCEPTED](../event/EVT-2150-016.md) · `EVT-2150-016`
- This node → records → [WD05 · 16 · DES → ANA · ACCEPTED](../event/EVT-2150-003.md) · `EVT-2150-003`
- This node → records the final heads in → [WD05 · Journal checkpoint](../evidence/WD05-CHECKPOINT.md) · `WD05-CHECKPOINT`

## Incoming relationships

- [AMPEL360](../programme/AMPEL360.md) → demonstrates → This node · `AMPEL360`
- [Cooling](../sns/SNS-21-50.md) → includes → This node · `SNS-21-50`
- [21-50 · Reproduction guide](STUDIES.md) → explains how to reproduce → This node · `STUDIES`
- [WD06 · Retrospective checks](WD06-CASE.md) → replays the signed evidence from → This node · `WD06-CASE`
