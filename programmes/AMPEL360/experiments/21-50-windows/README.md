# AGES / CLDB · When to reopen a decision on the 21-50 bracket

**S-ATLAS · AMPEL360 — Aircraft Master Programme for the Engineering Lifecycle · 16 December 2026**

This synthetic study supplements the project README. [Illustrated report](S-ATLAS_AGES_CLDB_21-50.md) · [Review outcomes](derived/activation.json) · [Intervals by layout](derived/windows.csv) · [SQL query](windows.sql)

**Proposal.** For each assessment, record the conditions that justify the conclusion and the changes that would warrant a new review. A single bracket layout can be competitive under static loads, fail the vibration check on one aircraft series and qualify for review on another. The assessment history must allow a reviewer to reconstruct all three findings.

## How to reproduce the study

Extract the archive into a new directory. Use CPython 3.10 or later with SQLite and JSON support. Leave Python optimisation disabled. The reference run used CPython 3.13.2. The standard library provides all required modules. Preserve the original input bytes, including line endings. Run these commands from the directory containing this guide.

~~~sh
python -B check_projection.py
python -B reactivate.py --previous 1 --factor 1 --previous-damping 2200 --damping 11000
python -B reactivate.py --previous 1 --factor 1.003 --damping 11000
python -B reactivate.py --previous 1.146 --factor 1.147
python -B reactivate.py --audit
python -B windows.py trial
~~~

The first command queries the original CLDB 0.1.0 snapshot in read-only mode. The next three demonstrate the proposal to review bracket 597, the withdrawal of that proposal because of excessive deflection, and the replacement of 933 by 921. The fifth command repeats the vibration checks and negative controls. The final command rebuilds the static tables and recalculates all layouts. It creates a new output directory. Choose an unused directory name for each run.

To test the response to an input outside the study domain, run `python -B reactivate.py --factor 1.16`. Expect `HOLD` and exit code 2. The scripts run locally and write nothing to the CLDB, configuration management system or CSDB. These demonstration states apply only to the review queue. `WITHDRAW` withdraws a review proposal in the new context and preserves all previously recorded decisions.

## 1. How much evidence can we compress?

Pages 1–2 of the X21 0.1.0 report compare L / 597 and I / 682 on two interfaces. [comfort.py](comfort.py) reproduces the harmonic model VIB-2DOF-21-50 rev. 01. This study varies the equivalent modal damping of the floor while holding all other coefficients constant. At each integer frequency from 45 to 75 Hz, the RMS acceleration at FLOOR-P01-Z, including a 10% allowance, must meet a synthetic limit of 0.250 m/s². The harmonic force remains at 5 N RMS.

| Evidence retained for L / 597 | Check at 6,200 N·s/m | Outcome |
| --- | --- | --- |
| Only the peak frequencies of the two known cabins | 45 and 54 Hz, maximum 0.248635 m/s² | False acceptance |
| All 31 tones | 50, 51, 52 and 53 Hz exceed the limit, maximum 0.253867 m/s² | Rejection |
| Threshold derived for the fixed model and requirement | 6,200 N·s/m is below 6,399.392896… N·s/m | Rejection, subject to verification at all 31 tones |

Checking only the peak frequencies at the two endpoints would give 26 incorrect results across the 881 damping values on the grid. Within the study range, the dynamic determinant at each frequency has the form `D(c) = D0 + c D1`. The numerator of the acceleration response is independent of damping c. The constraint is equivalent to `|D(c)|² ≥ K²`. The calculation of K uses the force, frequency, complex support stiffness, allowance factor of 1.10 and response limit. For each tone, the `thresholds` routine verifies that the quadratic coefficient is positive and the linear coefficient is non-negative. Once these conditions hold, the maximum of the 31 thresholds gives a necessary and sufficient criterion for this specific check.

For L, the governing frequency is 52 Hz. The [audit](derived/activation.json) compares the analytical criterion with direct harmonic calculations in 54,684 individual tone checks, including evaluations just below and above the threshold for L. Numerical bisection gives the same threshold of 6,399.392896 N·s/m. Repeat the derivation and verification if the excitation, coupling, set of tones, uncertainty or requirement changes. This study draws no conclusions about overall comfort or frequencies between the tones.

## 2. Conditions for reconsidering bracket 597

In static model A, bracket 597 has a deflection of 0.54874236 mm. Its maximum load factor under proportional loading is 1.00229185947. At 1.003, deflection reaches 0.55038859 mm and exceeds the limit even in the CUSTOM cabin. Bracket 682 reaches 0.53481878 mm. The static and vibration checks are independent by design. Requiring a given case to pass both checks is a new assumption for this study. The installation still requires separate validation.

The 6.942 g difference in the X21 report applies to the brackets alone. The study assumes that the CUSTOM interface is already in place. The evidence cannot establish a net reduction in installed mass, cost, energy use or emissions.

## 3. When to reconsider a rejected alternative

The reason for rejection determines the review priority.

| Reason | Information required | Action |
| --- | --- | --- |
| Constraint violation | Margin, units, critical condition and requirement revision | Recalculate the response if the physics changes. If only the threshold changes and the retained data are sufficient, reapply the rule. |
| Dominance by other alternatives | Population, objectives and identities of all dominating layouts | Repeat the comparison even if the candidate’s own response deteriorates. |
| Insufficient or obsolete evidence | Missing evidence, context and responsible authority | Defer the conclusion and request the evidence. |

The G1 encoding uses ten binary rib choices. Let λ be the factor applied uniformly to the static loads of configuration A, with 1 ≤ λ ≤ 1.15. The objectives are to minimise mass and cost index. The linear model, population and access rule remain fixed. Increasing the load alone cannot make any of the 917 layouts already infeasible in A feasible again.

For each of the 107 initially feasible layouts, define three quantities.

- **Uᵢ** is the smaller of 0.550 mm divided by the initial deflection and 140 MPa divided by the initial stress.
- **Dᵢ** is the set of layouts feasible in A that are at least as good as layout i on both objectives and strictly better on at least one.
- **Lᵢ** is the largest value of U among the members of Dᵢ, or zero if Dᵢ is empty.

Within the study domain, layout i is non-dominated if and only if **Lᵢ < λ ≤ Uᵢ**. At λ = Lᵢ, the last dominating layout is still feasible. The [CSV results](derived/windows.csv) restrict each interval to the study domain. Use the `pareto_somewhere` flag and the endpoint inclusion flags, as 67 rows represent empty intervals. The demonstrator returns `HOLD` within numerical guard bands of 10⁻⁸ around a load factor boundary and 10⁻⁵ N·s/m around a vibration threshold. These bands have no standing as industrial tolerances or estimates of model uncertainty.

| Comparison | Observed result |
| --- | --- |
| Endpoints only, a grid spaced at five percentage points, then exact intervals | 24, 34 and 40 distinct layouts on the front, respectively |
| From +14.6% to +14.7% | The front retains five members. Layout 921, initially dominated by 29 layouts, replaces 933. |
| At +15%, comparisons only with the original front | 38 feasible candidates remain, resulting in 33 excess proposals |
| At +15%, all original dominance relationships | 869, 918, 921, 922 and 937 |
| At +15%, Hamming distance ≤ 2 from any of the 19 layouts on the original front | 455 alternatives plus the 19 initial layouts. The search misses 921. |

This test evaluates one specific similarity metric. It provides no measure of neural network performance. The [direct recalculation](oracle.py) uses the same mathematical model with an implementation independent of the interval calculation. The 221 load factors comprise 151 evenly spaced points and the midpoints of the 70 intervals defined by 69 changes in feasibility. The inequalities verify the endpoints separately. See [summary.json](derived/summary.json) for numerical results and maximum discrepancies.

**A counterexample to reuse outside the domain.** In scenario B, the deflection limit increases from 0.550 to 0.650 mm. Layout 341, excluded in A, joins the front. An index restricted to the 107 layouts feasible in A cannot find it. The comparison must cover the full population again. See [retrieval.json](derived/retrieval.json).

## 4. Integration with the existing CLDB

The [query](windows.sql) uses the `bracket` view and the `dominance` table within scope 21-50/G1 and reads only scenario A. [check_projection.py](check_projection.py) opens the original SQLite snapshot in read-only mode, verifies its hash, compares the 3,584 pairs with those derived from the objectives and reconstructs all 221 fronts. See the [verification results](derived/projection.json). The CSV also contains B and C for retrospective comparisons. The interval calculation uses no verdicts from B or C.

For future integration, resolve the `source_revision`, `physical_context`, `assessment_rule`, `population` and `response` references from the incoming context. Derive a projection from their combination. Retain the rationale, the identities of the layouts that establish dominance and the rule version. When a dependency changes, open a new `change_event`, repeat the check and submit a `proposal` for review if warranted. The demonstrator returns local JSON only. The caller selects a fixed synthetic case. The demonstrator has no connector to detect real changes.

A new configuration decision requires its own authority and evidence. An authoring request to the Common Source Data Base (CSDB) also requires consistent applicability, structural data and revisions. Keep the assembly relationship `PART_OF` separate from the load transfer relationship `TRANSFERS_LOAD_TO`. The separately supplied X21 0.2.0 contract applies.

## 5. Lessons from the background material

- **Associative memory.** Similarity can rank search results. Checking all dependencies keeps dissimilar cases such as 921 visible. Measure losses in recall and false acceptances separately.
- **QRAM and amplitude encoding.** The ability to address a population does not guarantee arbitrary retrieval of every classical record. A compact index points to the complete evidence. The potential benefit is less work to answer a well-defined question.
- **Conditional control.** The feed-forward analogy concerns the choice of the next check based on the previous result. The programme uses classical computation. A statistical model can suggest priorities. A reproducible rule determines which checks are required.
- **Next experiment.** Compare exhaustive search, a dependency index and approximate retrieval with equivalent access to the data. Use families excluded from index construction to measure build and update costs, latency, memory, energy and false exclusions. The present study did not measure computational advantage or evaluate QAOA, quantum hardware or neural network training.

### References

- [J. de Kleer, An assumption-based TMS, 1986](https://doi.org/10.1016/0004-3702(86)90080-9). Justifications depend on sets of assumptions. The Pareto rule developed here is specific to G1.
- [V. Giovannetti, S. Lloyd, L. Maccone, Quantum random access memory](https://arxiv.org/abs/0708.1879).
- [R. Raussendorf, D. Browne, H. Briegel, Measurement-based quantum computation with cluster states](https://arxiv.org/abs/quant-ph/0301052).
- [E. Tang, A quantum-inspired classical algorithm for recommendation systems](https://arxiv.org/abs/1807.04271). The comparison depends on the access and sampling model.
- [G. Low, V. Kliuchnikov, L. Schaeffer, Trading T gates for dirty qubits in state preparation and unitary synthesis](https://arxiv.org/abs/1812.00954). Include preparation costs and auxiliary resources in the assessment.

The G1 inputs come from the S-ATLAS CLDB 0.1.0 package and the harmonic model comes from the X21 profile. The intervals, intermediate simulations and information loss tests are new work. The separate X21 0.2.0 package preserves the historical report covering eight XML instances.
