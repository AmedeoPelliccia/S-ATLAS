# S-ATLAS · Technical reports

[Programme README](../README.md) · [Glossary](../../../System-of-Systems/docs/GLOSSARY.md) · [Reproduction guide](REPRODUCE.md)

These reports document [AMPEL360](../README.md), Amedeo Pelliccia’s personal implementation of S-ATLAS.

**System 21 · Environmental Control · SNS 21-50 Cooling**

Select a title to read the report in Markdown or open the corresponding PDF. All five studies use synthetic data.

| Markdown report | Engineering question | PDF |
| --- | --- | --- |
| [01 · System 21, Environmental Control](../studies/system-21/S-ATLAS_21_ECS_v0.1.0.md) | Where can information be lost across the 70 handoffs between tools, functions and responsibilities? | [PDF](../studies/system-21/S-ATLAS_21_ECS_v0.1.0.pdf) |
| [02 · Cooling pack bracket, optimisation and AGES memory](S-ATLAS_21-50_AGES.md) | Which of the 1,024 layouts do classical methods and simulated QAOA recover? | [PDF](S-ATLAS_21-50_AGES.pdf) |
| [03 · CLDB 0.1.0, schema and validation](S-ATLAS_CLDB_v0.1.0.md) | When can a physical response be reused and when must it be recalculated? | [PDF](S-ATLAS_CLDB_v0.1.0.pdf) |
| [04 · X21 0.1.0, reassessing a rejected bracket](../demonstrators/x21/S-ATLAS_X21_v0.1.0.md) | How does vibration verification inform the choice for each serial number and the resulting Data Modules? | [PDF](../demonstrators/x21/S-ATLAS_X21_v0.1.0.pdf) |
| [05 · AGES and the CLDB, when to reconsider a rejected bracket](../experiments/21-50-windows/S-ATLAS_AGES_CLDB_21-50.md) | What do we miss by retaining only vibration peaks or the initial and final configurations? | [PDF](../experiments/21-50-windows/S-ATLAS_AGES_CLDB_21-50.pdf) |

## Trace a decision through to publication

In report 04, the lighter support exceeds the vibration limit in the STD series. A different cabin interface allows it to meet the same requirement in CUSTOM. Report 05 shows how higher loads can rule out the same bracket again for a different reason.

The subsequent [X21 0.2.0 contract](../demonstrators/x21/CONTRACT.md) distinguishes the next higher assembly from the structure that receives the loads. The historical report describes eight XML files. The [updated verification](../demonstrators/x21/README.md) covers seven current and three historical XML files after revision of the two 21-50 descriptive modules.

## Data and checks

- [Structured System 21 dossier](../studies/system-21/dossier.json) and [local checks](../studies/system-21/test-results.txt)
- [Comparison of exhaustive search, simulated annealing and QAOA](../experiments/21-50-qaoa/README.md)
- [CLDB SQL schema](../demonstrators/cldb/CLDB_schema_v0.1.0.sql) and [50 checks](../demonstrators/cldb/reports/validation.json)
- [Load path trace](../demonstrators/x21/output/load_path_trace.json) and [102 X21 checks](../demonstrators/x21/checks/verification.json)
- [Pareto intervals](../experiments/21-50-windows/derived/windows.csv) and [221 comparisons](../experiments/21-50-windows/derived/sweep.csv)

The CLDB report in the documents directory is identical to the copy in the demonstrator. The AGES study archive contains the same PDF as report 02. These materials do not authorise aircraft changes or the release of operational instructions.
