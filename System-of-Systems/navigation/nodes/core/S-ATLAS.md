[System of Systems](../../README.md) · [Source](../../core.json)

# S-ATLAS

`core/S-ATLAS`

A programme-independent architecture for tracing engineering decisions from source records to publications and technical statements back to the evidence that supports them.

### One contract and one test for every handoff

A change to a requirement may call for a new calculation, cast doubt on a test result or require a revised description. The digital thread must show which relationship justifies each step.

**To get started**, follow a requirement to its supporting evidence, or trace a sentence in a Data Module back to the decision that justifies it. Arrows show the direction of each relationship. You can follow them in either direction.

You can use the core without selecting an aircraft, supplier or platform. Each programme defines its own exchange profile. Amedeo Pelliccia proposed this architecture.

## Outgoing relationships

- This node → connects through → [Digital thread](THREAD.md) · `THREAD`
- This node → preserves experience through → [AGES](AGES.md) · `AGES`
- This node → defines handoffs through → [Exchange contract](CONTRACT.md) · `CONTRACT`
- This node → sets out its proposed rules in → [Technical specification · WD05](../doc/WD05.md) · `WD05`

## Incoming relationships

- [Programme profile](PROFILE.md) → applies → This node · `PROFILE`
- [Authoritative sources](SSOT.md) → supplies facts to → This node · `SSOT`
- [Sustainability](SUSTAIN.md) → measures the outcomes of → This node · `SUSTAIN`
- [System of Systems](../doc/GUIDE.md) → describes → This node · `GUIDE`
- [Glossary](../doc/GLOSSARY.md) → describes → This node · `GLOSSARY`
