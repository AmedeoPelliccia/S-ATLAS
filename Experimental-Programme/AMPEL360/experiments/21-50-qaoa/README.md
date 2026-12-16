# 21-50 · Cooling pack bracket search

[Back to the implementation](../../README.md) · [Full study in Italian](../../docs/S-ATLAS_21-50_AGES.md) · [Download the experiment and evidence](../../S-ATLAS_21-50_AGES.zip)

**AGES-21-50-001 · Synthetic design study.** With 320 proposals per run, simulated annealing recovered all 19 reference trade-offs in 20 of 20 runs. A CPU simulation of the Quantum Approximate Optimization Algorithm (QAOA) did so in 18 of 20 runs. The [humidity experiment](../21-50-neural-humidity/README.md) separately studies electrical demand.

## Establishing the reference

Ten optional ribs in a five-bay planar frame give 1,024 layouts. We enumerated every layout under three load cases, screening tip displacement, nominal normal stress and two access restrictions. We minimised modelled bracket mass, including a fixed 60 g fitting allowance, and a dimensionless production cost index. The Pareto front contains the feasible layouts for which improving either objective requires worsening the other.

| Scenario | Tip limit | Load factor | Feasible layouts | Pareto layouts | Lightest feasible ID |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Reference | 0.550 mm | 1.00 | 107 | 19 | 597 |
| B · Revised requirement | 0.650 mm | 1.00 | 108 | 20 | 341 |
| C · Higher loads | 0.550 mm | 1.15 | 38 | 5 | 869 |

**B and C each start from A.** The stress limit remains 140 MPa. B reuses A's structural responses. Layout 341 displaced 0.55579 mm and became feasible under the revised limit. C requires new structural calculations. All 19 original front members failed the new checks. Five previously feasible but dominated alternatives entered the new front.

## Comparing the searches

Exhaustive enumeration took a median **29.85 ms**. For scenario A, annealing and QAOA used the same quadratic unconstrained binary optimisation (QUBO) model. Uniform sampling provided a control. Each run drew 64 proposals at each of five mass–cost weight settings. Duplicates counted towards the budget. Every distinct layout underwent the original structural and access checks.

| Method | Feasible draws | Distinct layouts | Runs finding all 19 | Elapsed time |
| --- | ---: | ---: | ---: | ---: |
| Simulated annealing | 95.94% | 32 | 20/20 | 9.07 ms |
| QAOA · ideal 10-qubit statevector, two QAOA layers | 80.94% | 125.5 | 18/20 | 95.24 ms |
| Uniform sampling | 10.47% | 275.5 | 0/20 | 7.99 ms |

The percentages, distinct counts and elapsed times are medians over 20 runs. Equal proposal counts allow different amounts of computation. Under a separate 250 ms budget, all three samplers found the full front in all 20 runs. The study used a CPU simulator and measured elapsed time. Quantum hardware performance and energy use remain untested.

At the 24-iteration limit, the QAOA angle optimiser reported convergence in 23 of 100 fits. Raising the cap to 160 produced 100 converged fits. Full-front recovery remained at 18 of 20 runs.

**Why verify every candidate?** At the two highest mass weights the exact QUBO minimum was layout 341, which failed the displacement limit in A. The surrogate score alone cannot establish feasibility.

## What the archive preserves

The archive retains 1,024 layout identities, 2,048 structural responses and 3,072 scenario verdicts. The Artificial General Evolutive System (AGES) can bring previously rejected or dominated layouts back for engineering review when the context changes.

A retrospective check counted how many of C's five front members had already appeared among the original 320 proposals in A. Simulated QAOA averaged 4.45, annealing 0.10 and uniform sampling 1.70. A classical rule devised after inspecting the results covered all three fronts in 80 layouts. These exploratory checks motivate a future test on unseen scenarios.

The planar model and illustrative costs support a discrete search comparison. Manufacturing qualification, three-dimensional joint behaviour, fatigue, buckling and flight suitability remain outside the study. Reassessment leaves the aircraft baseline unchanged.

## Replay the evidence

Extract [S-ATLAS_21-50_AGES.zip](../../S-ATLAS_21-50_AGES.zip) into a fresh directory. Run the following commands there with Python 3.10 or later and SQLite support. Keep Python assertions enabled.

```sh
python ages.py verify
python ages.py history --id 341
python ages.py history --id 869
python ages.py reactivated
python proposal.py B
python proposal.py C
```

Expect one reactivated layout in B and five in C. For numerical replay, activate a fresh virtual environment in the extracted directory. The reference run used Python 3.13.2 on Windows with one BLAS thread.

```sh
python -m pip install -r requirements.txt
python verify.py
python repeat.py ../AGES21_new_run
```

`verify.py` replays the fixed-budget draws using the archived angles. `repeat.py` also fits the angles, runs the sensitivity checks and rebuilds the database. Its destination must be a new directory. Compare `results/metrics.jsonl`, `results/summary.json` and `results/audit.json` with the archived evidence. Timings depend on the machine.
