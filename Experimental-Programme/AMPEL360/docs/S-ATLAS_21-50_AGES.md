[Report index](REPORTS.md) · [PDF edition](S-ATLAS_21-50_AGES.pdf)

# S-ATLAS 21-50 · Cooling pack bracket

**AGES-21-50-001** · Cooling · QAOA, classical optimisation and AGES memory · 16 December 2026 · Synthetic model · LC-A

## 01 · Results — Which method should we choose?

Ten optional ribs give 1,024 possible layouts. We can evaluate them all, so the complete Pareto front calculated directly from the model provides the reference for this decision.

> **The classical method remains the first choice.** With the same budget of 320 proposals, simulated annealing recovered all 19 Pareto points in 20 out of 20 runs. QAOA simulated on a CPU did so in 18 out of 20. Direct enumeration also guarantees completeness within this family.

### Scenario A · Mass and cost of all 1,024 alternatives

![Installed mass in grams against cost index for 1,024 alternatives. Candidates 597 and 682 mark the ends of the Pareto front.](assets/ages-21-50-pareto.png)

The chart distinguishes 917 rejected alternatives, 88 feasible but dominated alternatives and 19 on the Pareto front. A lower cost index is preferable.

| Candidate | ID | Installed mass (g) | Cost index | Tip displacement (mm) | Stress (MPa) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Minimum mass | 597 | 155.689 | 193.57 | 0.5487 | 95.4 |
| Minimum cost | 682 | 162.631 | 139.58 | 0.5332 | 90.5 |

The synthetic cost index has no currency unit. Layout 597 saves 6.94 g compared with 682 and increases the cost index by 53.99 points. Against the 0.550 mm displacement limit, 597 has only 0.00126 mm of margin. This calls for a sensitivity analysis.

> **Scope of the conclusion.** Geometry, material, loads, costs and criteria are study assumptions. The result applies to a discrete planar frame. Actual pack data, three-dimensional analysis, physical tests and ALM process qualification are still required.

## 02 · Model — Ten ribs and three load cases

Only the diagonals vary between layouts. The two left-hand ends are fixed. The loads act at the upper right node. The coloured lines show the projected ribs.

![Frames 597 and 341 use different diagonals in the last bay.](assets/ages-21-50-ribs.png)

| ID | Ribs R01 to R10 | Result |
| ---: | --- | --- |
| 597 | `1010101001` | Feasible in A |
| 341 | `1010101010` | Rejected in A, recovered in B |

The two layouts differ only in the last bay. The leftmost bit represents R01. In each bay the first bit selects the rising diagonal and the second selects the falling diagonal. Projected intersections do not form shared nodes.

### Synthetic parameters fixed before the comparison

| Item | Model definition |
| --- | --- |
| Nodes and envelope | 12 nodes, 5 bays, length 161 mm, height tapering from 70 to 42 mm |
| Elements | 16 fixed and 10 optional beams, rigid joints, 30 free degrees of freedom |
| Idealised material | E = 70,000 MPa, density = 2.7 g/cm³, linear isotropic behaviour |
| Forces (Fx, Fy) in N | (0, −1,250) / (+560, −720) / (−420, +900), applied separately |
| Limits in A | Resultant displacement of 0.55 mm and nominal stress of 140 MPa |
| Assumed access | Pairs R03+R04 and R07+R08 are prohibited to keep two openings clear |
| Mass | Sum of beam volumes multiplied by density, plus 60 g for common fasteners |

The calculation uses Euler–Bernoulli frame elements. For each layout we solve the elastic system for the three load cases. The check uses the maximum tip displacement and the maximum nominal normal stress at beam ends, combining axial loading and bending.

**What does cost represent?** The index starts at 100 and adds terms for rib mass, cleaning and local interference. These terms are illustrative. The openings provide a simplified geometric check. Build supports, orientation, defects, buckling, fatigue, vibration and actual inspection access still require assessment.

## 03 · Comparison — Performance with the same proposal budget

Each method ran 20 times. Each run generated 64 proposals for each of five mass–cost weightings. Duplicates count towards the yield. Each distinct configuration is checked once per run.

### Median results for 320 proposals

| Method | Feasible | Distinct IDs | Points recovered on the exact front | Runs with 19/19 points | Time |
| --- | ---: | ---: | ---: | ---: | ---: |
| Classical · Simulated annealing | 95.94% | 32 | 19 | 20 / 20 | 9.07 ms |
| QAOA · Simulator | 80.94% | 125.5 | 19 | 18 / 20 | 95.24 ms |
| Uniform random sampling | 10.47% | 275.5 | 4 | 0 / 20 | 7.99 ms |

The two incomplete QAOA runs found 18 points each. The median ratio of recovered to exact hypervolume was 100% for both guided methods and 90.33% for uniform sampling.

### Timings on the same processor

The table gives the median and the bounds of the 25th–75th percentile interval in milliseconds, shown by the dark line in the original chart. Values from the archived `results/summary.json` are rounded to two decimal places.

| Method | 25th percentile (ms) | Median (ms) | 75th percentile (ms) |
| --- | ---: | ---: | ---: |
| Simulated annealing | 8.70 | 9.07 | 10.99 |
| Enumeration | 27.56 | 29.85 | 34.96 |
| Simulated QAOA | 88.49 | 95.24 | 109.48 |

Enumeration solves all 1,024 frames directly in one batch. Visiting the full discrete family lets us verify the front directly.

### Second comparison · A common 250 ms window

We counted only complete cycles through all five weights within the window, reusing calculations within each run. All three samplers found the entire front in every run. Even uniform sampling visited every configuration within the window. On this problem the time limit does little to distinguish the methods.

> **Computational cost and limits of the comparison.** The median QAOA runtime is about 10.5 times the annealing runtime. Timing includes encoding, search, sampling and verification. The same 320 final proposals can require different amounts of internal work. All implementations ran on a CPU. The study used no quantum processor and made no calibrated energy measurement.

## 04 · Verification — What does QAOA optimise?

The quadratic unconstrained binary optimisation model (QUBO) assigns each combination a cost score. An independent structural check determines whether a proposal can enter the engineering comparison.

### Objective minimised for each weight *w*

> *w* × normalised mass + (1 − *w*) × normalised cost + 0.45 × empty bays + 0.60 × blocked openings

The scale endpoints are the frame with no ribs and the frame with all ribs.

### Exact QUBO minima and minima after verification

| Mass weight | QUBO minimum | Check in A | Feasible minimum |
| ---: | ---: | --- | ---: |
| 0.00 | 682 | Feasible | 682 |
| 0.25 | 682 | Feasible | 682 |
| 0.50 | 682 | Feasible | 682 |
| 0.75 | 341 | Rejected | 342 |
| 1.00 | 341 | Rejected | 597 |

To find the feasible minimum, we apply the same weights to mass and cost over the feasible alternatives only. The empty-bay penalty approximates stiffness without modelling the structural equations. Even an exact QUBO solution violates the displacement limit for two of the five weights.

### Why sampling recovers more points than the minima alone

The procedure checks every sample, including those that do not minimise the QUBO, and retains the non-dominated proposals. The five exact minima of the simplified model yield just one distinct feasible ID. Recovering a complete front and finding a QUBO minimum are different objectives.

The simulator uses 10 ideal qubits, depth *p* = 2 and expectation values computed over the full state vector. For each weight it selects from eight starting points and optimises four angles with L-BFGS-B. Annealing uses 64 chains with eight sweeps of ten proposed bit flips, one per bit in each sweep.

> **Angle sensitivity check.** With a cap of 24 iterations, 77 of 100 optimisations reach the cap. Raising the cap to 160 allows all 100 to converge under the numerical criterion. Full coverage remains at 18 of 20 runs, and the median runtime rises to about 115 ms.

## 05 · AGES memory — The value of rejected alternatives

**AGES · Artificial General Evolutive System.** The experiment retains the history of each candidate. Each new assessment has its own scenario and links back to the previous verdict.

| Scenario | Limit | Loads | Feasible | Pareto | Lightest ID |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Reference | 0.55 mm | 100% | 107 | 19 | 597 |
| B · Different criterion | 0.65 mm | 100% | 108 | 20 | 341 |
| C · New loads | 0.55 mm | 115% | 38 | 5 | 869 |

### B · Same physical conditions, new criterion

Layout 341 reaches 0.55579 mm. In A it exceeds the limit by 0.00579 mm. In B it becomes the lightest feasible design at 154.287 g. The archived responses suffice to reclassify every alternative. An independent recalculation confirmed that reuse was valid. The revised threshold is an experimental assumption and gives no authority to alter a real requirement.

### C · The model must be solved again

Loads increase by 15% relative to A. None of the original 19 points remains feasible. All five new points were dominated in A. The displacement of 869 rises from 0.47774 to 0.54940 mm. Keeping only the previous winners would have discarded every new Pareto solution.

| ID in C | Mass (g) | Cost index | Tip displacement (mm) |
| ---: | ---: | ---: | ---: |
| 869 | 159.318 | 203.93 | 0.54940 |
| 921 | 160.974 | 194.51 | 0.52712 |
| 918 | 161.016 | 190.03 | 0.54278 |
| 937 | 162.674 | 177.61 | 0.54753 |
| 922 | 162.861 | 176.23 | 0.53408 |

### Exploratory analysis · Candidate diversity

Among the 320 proposals generated for A, QAOA had already visited an average of 4.45 of the five future points in C, compared with 0.10 for annealing and 1.70 for uniform sampling. This is a retrospective measure. A classical rule devised after the analysis, with one diagonal per bay and at most one extra diagonal, also recovers all three fronts with 80 candidates. The experiment demonstrates no quantum advantage.

## 06 · Architecture — Latent memory and sources

The prototype stores calculation data separately from its SQLite index. Automatic queries produce results for review. The prototype has no write access to a CSDB or a product baseline.

### How to retrieve a decision

| Object | Role and integrity check |
| --- | --- |
| Study sources | Model, requirements, responses and verdicts with SHA-256 digests |
| Derived memory | 1,024 layouts, 2,048 physical responses and 3,072 assessments across the three scenarios |
| `trace` view | Links IDs, values, criteria, verdicts and source file rows |
| `reactivated` view | Retrieves the six transitions from rejected or dominated to Pareto status |
| Validity check | A change to a source digest stops automatic retrieval |
| Authority | The responsible engineer assesses the proposal. Release requires authorisation. |

The database can be rebuilt from source files. Tests covered reconstruction, blocking writes through the reader and rejecting a stale record after a simulated material change. Digests check local consistency. Industrial use would require authenticated sources and independent signatures.

### Numerical checks and validity limits

The simple cantilever test matches the double-precision analytical solution to within 10⁻¹². Direct pairwise comparison also verified the front. We compared QUBO, Ising and direct formulations for all 5,120 weight–configuration pairs. The single-layer circuit matches the explicit matrix product to within 10⁻¹³.

These tests verify the implemented calculation. Tightening the displacement limit in A from 0.550 to 0.545 mm already changes the minimum-mass solution from 597 to 405. A geometry decision requires actual material properties, tolerances and robust margins.

### Method references

- Farhi, Goldstone, Gutmann · [A Quantum Approximate Optimization Algorithm](https://arxiv.org/abs/1411.4028)
- Kotil et al. · [Quantum approximate multi-objective optimization](https://doi.org/10.1038/s43588-025-00873-y)
- Applied Sciences · [Topology Optimization of an Aerospace Bracket](https://www.mdpi.com/2076-3417/13/24/13218)
- EASA · [CM-S-008, Issue 04, Additive Manufacturing](https://www.easa.europa.eu/sites/default/files/dfu/cm-s-008_issue-04_final-tracked.pdf)
