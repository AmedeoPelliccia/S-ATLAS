[System of Systems](../../README.md) · [Source](../../../Lifecycle-Business-Rules/documentation_rules.json)

# Documentation · FIRST_FLIGHT and DELIVERY

`core/WD08-DOC-RULES`

Eleven L-BREX rules check readiness for one event, aircraft, configuration and recipient.

**An aircraft configuration is incomplete until its applicable technical documentation is complete, verified and available for its intended use.**

LB-910 to LB-916 check the scope, exact issues, timing, access, engineering meaning and disposition. FIRST_FLIGHT adds LB-917 and LB-918 for Configuration Zero and controlled test instructions. DELIVERY adds LB-919 and LB-920 for the individual aircraft and released set. Open **Source** for the test-only policy. No check authorises a flight or a delivery.

## Outgoing relationships

- This node → is evaluated by → [L-BREX 0.7 · Interpreter](ENGINE07.md) · `ENGINE07`

## Incoming relationships

- [Aircraft documentation before first flight and each delivery](../doc/WD08-DOCS.md) → defines the two events checked by → This node · `WD08-DOCS`
- [WD07 · Discipline guides](../doc/L-BREX.md) → describes the evidence required by → This node · `L-BREX`
