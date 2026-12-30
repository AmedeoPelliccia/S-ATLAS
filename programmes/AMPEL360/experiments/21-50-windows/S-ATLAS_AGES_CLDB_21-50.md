# When to reconsider a rejected bracket

**S-ATLAS · AGES and CLDB · AMPEL360 · SNS 21-50 · Synthetic study of 16 December 2026**

[Report index](../../docs/REPORTS.md) · [PDF edition](S-ATLAS_AGES_CLDB_21-50.pdf) · [Reproduce the study](README.md) · [Results](derived/activation.json)

The L / 597 combination exceeds the vibration limit in the STD cabin and meets it in the CUSTOM cabin. What evidence must AGES retain to assess a third cabin without accepting a combination that fails the requirement?

## 1. The peak frequency shifts as damping changes

In the X21 model, the peak response occurs at 54 Hz for STD and 45 Hz for CUSTOM. Set the equivalent floor damping to **6,200 N·s/m**. Both frequencies now pass the check, but four others fail.

![RMS acceleration with a 10% allowance. The response at 45 and 54 Hz meets the 0.250 m/s² limit. It exceeds the limit from 50 to 53 Hz.](assets/frequencies.png)

The plot shows the 45–56 Hz portion of the 31 tones assessed. The open circles mark the two original peak frequencies. The peak now occurs at **52 Hz**.

| Check at 6,200 N·s/m | Maximum (m/s²) | Tones above the limit | Outcome |
| --- | ---: | ---: | --- |
| 45 and 54 Hz only | 0.248635 | 0 of 2 | False acceptance |
| All tones from 45 to 75 Hz | 0.253867 | 4 of 31 | Correct rejection |

The study covers 881 damping values from 2,200 to 11,000 N·s/m in steps of 10 N·s/m. Checking only the two original peak frequencies would incorrectly accept **26 consecutive cases**, from 6,140 to 6,390 N·s/m. This count depends on the chosen grid. It cannot predict the probability of an error in service.

> **Proposed rule for the Common Latent Database**
>
> Retain links to the full response and the rule used to assess it. A derived threshold can speed up a specific check. If the question changes, AGES must be able to repeat the comparison using the original data.

The [X21 0.1.0 report](../../demonstrators/x21/S-ATLAS_X21_v0.1.0.md) documents the two initial cases. [comfort.py](comfort.py) contains model `VIB-2DOF-21-50` rev. 01 and requirement `REQ-COMF-21-50-001` rev. 01. The intermediate case is a new simulation. The 0.250 m/s² limit is illustrative.

## 2. Two conditions for reconsidering bracket 597

In this study, vibration depends on the cabin interface. Deflection depends on the static loads. A single “accepted” status would conceal two separate checks and two distinct reasons to reopen the decision.

![Conditions for reconsidering bracket 597. The bracket passes both checks when damping is at least about 6,399.39 N·s/m and the load increase is at most about 0.229%.](assets/conditions.png)

| Simulated case | Peak (m/s²) | Deflection (mm) | L / 597 |
| --- | ---: | ---: | --- |
| 1 · STD, initial load | 0.388123 | 0.548742 | Rejected for vibration |
| 2 · CUSTOM, initial load | 0.201951 | 0.548742 | Eligible for review |
| 3 · CUSTOM, +0.3% | 0.201951 | 0.550389 | Rejected for deflection |

Across the 31 tones, the 52 Hz tone sets the damping threshold at approximately **6,399.39 N·s/m**. With a deflection limit of 0.550 mm, bracket 597 can accommodate a load increase of only 0.2292%. At +0.3%, bracket 682 remains within the limit at 0.534819 mm and also passes the vibration check.

> **Only one check may change status.** In case 3, AGES withdraws the proposal to review bracket 597 and retains the successful vibration result in its original context. Deflection is the new reason for rejection. The record still allows a reviewer to reconstruct the earlier decision for the CUSTOM series.

The study scales all static loads uniformly and holds the harmonic force at 5 N RMS. Only the damping changes at the interface. The two models are independent by design. These thresholds apply to the study only and have no standing as design limits.

## 3. A bracket can become competitive even as its performance deteriorates

To identify such a bracket, AGES must retain the identities of the alternatives that dominated it on mass and cost, together with the point at which each one ceases to be feasible.

### Checking only the endpoints misses 16 configurations

Of the 1,024 layouts, 107 meet the initial constraints. As the load increases by up to 15%, 40 layouts appear on the Pareto front at least once. The front includes 19 layouts at the start and five at the end. **Sixteen appear only between the endpoints.**

![Pareto intervals for six layouts. Layout 405 succeeds 597. Layouts 409, 933 and 921 succeed 421 in that order.](assets/intervals.png)

An open circle marks an excluded endpoint. At that point, the last alternative that dominates the candidate is still feasible. The [interval table](derived/windows.csv) lists the bounds and the alternatives that kept each candidate off the front.

### Layout 921 replaces 933 while the number of solutions stays constant

| Load increase | Deflection of 933 (mm) | Deflection of 921 (mm) | Pareto front · 5 solutions |
| --- | ---: | ---: | --- |
| +14.6% | 0.549808 | 0.525285 | Includes 933, excludes 921 |
| +14.7% | 0.550288 | 0.525743 | 921 replaces 933 |

The deflection of 921 also increases. At +14.7%, layout 933 exceeds the 0.550 mm limit. It was the last of the 29 alternatives that dominated 921. The membership of the front changes even though its size stays at five.

At +15%, none of the 19 initial solutions remains feasible. Keeping only comparisons with those 19 leaves 38 candidates. The **3,584 original dominance relationships** among the 107 initially feasible layouts identify the five remaining non-dominated layouts.

Verification involved 226,304 static recalculations at 151 regularly spaced points and 70 intermediate points. The [SQL query](windows.sql) on the read-only CLDB 0.1.0 snapshot reproduces the same [221 fronts](derived/sweep.csv). The [verification results](derived/projection.json) document the numerical comparison. The study involved no physical tests.

## 4. What AGES must retain

For each conclusion, record the supporting evidence, the assumptions it depends on and the change that would require a new check. The CLDB can then propose a targeted review.

| Item | Information required |
| --- | --- |
| Original evidence | Identify the responsible source, revision, units and hash. Link the responses at all 31 tones, the layout and the requirement to their respective versions. |
| Reason for rejection | Distinguish a limit exceedance, dominance by another candidate and missing data. For 921, also record the identity of 933. |
| Review rule | Retain the domain of validity and threshold values. Specify whether each interval includes its endpoints. A new layout or rule invalidates the index. |
| Event and authority | Record the change, the check to repeat and the affected occurrences. AGES proposes the review. The authorised function retains decision authority. |

### Three ideas from quantum computing

- **Address-based access.** The analogy with QRAM concerns selection. The index resolves a reference to the complete evidence. This approach makes no assumption that ten qubits can store 1,024 complete case files.
- **Conditional control.** The feed-forward analogy concerns how a result determines the next step. An interface change triggers the vibration check. A load change triggers the static check.
- **Classical comparison.** Include preparation, updating and verification costs when evaluating an accelerator. Here, a search within two bit changes of the 19 initial layouts examines 455 alternatives and misses 921.

### From review to publication

A successful check alone cannot determine the wording of a Data Module. Under the [X21 contract](../../demonstrators/x21/CONTRACT.md), the next higher assembly (NHA) can be named as the load receiver only when PLM and the structural analysis identify the same occurrence. For CUSTOM, the cabin floor crossbeam receives the load.

### References and limitations

The quantum analogy applies to the architecture. This experiment uses deterministic classical computation. It involved no QPU runs or measurement of quantum advantage. De Kleer’s work provides the direct reference for conditional justifications.

- J. de Kleer (1986), [An assumption-based TMS](https://doi.org/10.1016/0004-3702(86)90080-9), *Artificial Intelligence* 28, 127–162.
- V. Giovannetti, S. Lloyd, L. Maccone, [Quantum random access memory](https://arxiv.org/abs/0708.1879).
- R. Raussendorf, D. Browne, H. Briegel, [Measurement-based quantum computation with cluster states](https://arxiv.org/abs/quant-ph/0301052).
- E. Tang, [A quantum-inspired classical algorithm for recommendation systems](https://arxiv.org/abs/1807.04271).
