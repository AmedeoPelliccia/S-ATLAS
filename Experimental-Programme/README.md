# Experimental Programme

[Start](../README.md) · [System of Systems](../System-of-Systems/readme.md) · [Navigation contract](../System-of-Systems/navigation/CONTRACT.md)

Each implementation has a dedicated directory and namespace. A programme owns its mappings, engineering records, configuration identifiers, test results and publication examples. Dependencies point from the implementation to the common model.

## AMPEL360

[Aircraft Master Programme for the Engineering Lifecycle](AMPEL360/README.md) is Amedeo Pelliccia’s personal implementation of S-ATLAS. The eWTW study uses synthetic examples for System 21. Its selections have no normative effect on other programmes.

| Question | Entry |
| --- | --- |
| Where can meaning be lost in System 21? | [Environmental control](AMPEL360/navigation/nodes/system/SYSTEM-21.md) |
| Which systems exchange information about the cooling pack? | [SNS 21-50](AMPEL360/navigation/nodes/sns/SNS-21-50.md) |
| When can a discarded design be reconsidered? | [Layout 597](AMPEL360/navigation/nodes/layout/LAYOUT-597.md) |
| Can a correctly structured XML file still describe the wrong load path? | [Exchange rules](AMPEL360/demonstrators/x21/CONTRACT.md) |
| How can a design assistant change the correct feature? | [FreeCAD preview and controls](AMPEL360/demonstrators/freecad-21-50/README.md) |
| Can two accepted deliveries be used together? | [WD08 criterion comparison](AMPEL360/demonstrators/wd08-21-50/README.md#criterion-comparison) |
| Can we reproduce the rule checks and the AGES history? | [21-50 verification guide](AMPEL360/demonstrators/README.md) |
| Where are the complete studies and sources? | [Reports](AMPEL360/docs/REPORTS.md) · [Graph](AMPEL360/navigation/README.md) |

## Reproduction notes

The archived X21 replay compares numerical records byte for byte. On the Linux environment used to assemble this edition, rounding affected 17 of 124 frequency points. The maximum absolute difference in acceleration or its bounds was below 5.6 × 10⁻¹⁷ m/s². The archived replay returned `REPLAY_MISMATCH`. Its original inputs, outputs and comparison rules are preserved.

A fresh build in a separate directory passed 102 checks. The simulated decisions and all ten XML files matched the archive. The verifier compares saved structural evidence by hash. A new Issue 6 schema or BREX validation was outside this run.

To reproduce the fresh run, install the dependencies listed in [the profile guide](AMPEL360/demonstrators/x21/README.md), then run these commands from the repository root with a new output directory.

```sh
cd Experimental-Programme/AMPEL360/demonstrators/x21
python -B exchange.py build trial
python -B verify.py trial
python -B portable/verify_replay.py .
```

The [CLDB](AMPEL360/demonstrators/cldb/README.md) and [conditional Pareto study](AMPEL360/experiments/21-50-windows/README.md) provide separate checks for latent knowledge and reassessment.

## Adding another programme

Supply a new directory with a README, source snapshots and a trusted `navigation/profile.py` adapter. Set a distinct `NAMESPACE`. Implement `build(root)` to return node records, typed edges and routes. Follow the [navigation contract](../System-of-Systems/navigation/CONTRACT.md). Build that profile separately and compare the core graph with a core-only build.
