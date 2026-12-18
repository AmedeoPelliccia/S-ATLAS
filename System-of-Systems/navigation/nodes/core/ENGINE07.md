[System of Systems](../../README.md) · [Source](../../../Lifecycle-Business-Rules/engine07.py)

# L-BREX 0.7 · Interpreter

`core/ENGINE07`

Inspect the reference interpreter and its tests for evidence, units and gate consistency.

Use the **Source** tab to inspect or download the interpreter. Review the profile schema `lbrex-0.7.schema.json` and tests `test_engine07.py` alongside the code. The offline reader displays the source without executing it.

## Outgoing relationships

- This node → implements selected checks from → [Technical specification · WD07](../doc/WD07.md) · `WD07`

## Incoming relationships

- [WD07 · Decision points](SAT-DP-07.md) → includes decisions on checks exercised by → This node · `SAT-DP-07`
- [Lifecycle rules checker](../doc/WD08-CHECKER.md) → builds on → This node · `WD08-CHECKER`
- [Documentation · FIRST_FLIGHT and DELIVERY](WD08-DOC-RULES.md) → is evaluated by → This node · `WD08-DOC-RULES`
