# WD08 · Deflection margin and a trial guard

[WD08 studies](README.md) · [Trial policy](quantity_profile.json) · [Review script](quantity_review.py) · [Tests](test_quantity_review.py)

Local review for H-03 and H-07. The two WD07 comparisons below have no recorded uncertainty allowance or guard for this task. A reviewer can reproduce the numerical margins. A structures engineer still needs a justified uncertainty model, its applicability to the specific prediction, and a decision rule from the responsible authority before drawing a guarded conclusion.

## Reproduce

From this directory, with the WD07 replay dependencies installed, run

```sh
python -B quantity_review.py
python -B -m unittest -v test_quantity_review
```

The optional structural check uses `jsonschema` with Draft 2020-12 support. Without it, that one test is reported as skipped. The reference interpreter always checks the profile semantics.

The [fixture verifier](pilots08.py) rebuilds the pinned [WD07 report](../wd07-21-50/report07.json) over the signed synthetic history and checks the report bytes. The review pins each comparison by its own evidence digest. A signed delivery does not authenticate a later hypothetical allowance. The trial runs in memory and has no path to change the decision or qualify hardware.

## What changes with the guard?

All lengths are in millimetres. Both cases have a limit of 0.550 mm. The two hypothetical columns use the **same synthetic uncertainty allowance of 0.001 mm**. The values illustrate sensitivity only. No uncertainty estimate was inferred from the number of decimal places.

| WD07 case | Recorded margin | Original | Evidence absent | Guard 0.001 mm | Guard 0.002 mm |
| --- | ---: | --- | --- | --- | --- |
| STATIC-A-597 | 0.0012576403732335 | WITHIN | UNASSESSED · BLOCK | WITHIN · PASS | OUTSIDE · HOLD |
| STATIC-C-597 | −0.0810537135707817 | OUTSIDE | UNASSESSED · BLOCK | OUTSIDE · HOLD | OUTSIDE · HOLD |

**BLOCK applies only to the additional claim that the margin covers a valid guard.** Absence is recorded as missing evidence. The original adverse comparison stays visible even when the guarded assessment is unavailable. A PASS applies solely to the stated hypothetical inputs. No case authorises a transfer, engineering acceptance or release.

## Trial policy

- LB-901 requires the synthetic basis tag and the exact case digest. It requires a nonnegative allowance and evaluates `within_band(guard, allowance, tip_limit)` with both bounds read from facts. This illustrative policy sets the recorded limit as a cap on the guard. Missing or invalid operands, an inverted band, a mismatched binding or a failed range check block the additional claim. No input defaults to zero.
- LB-902 checks `gte_qty(margin, guard)` with equality included. Valid evidence and insufficient margin produce HOLD. Both rules run for traceability. The combined guarded assessment is UNASSESSED whenever the basis check fails, even if a numerical subcheck ran.
- The adapter only accepts the four trial fields. Quantities use the existing fixed-point strings with explicit units. The new adapter flags signed zero in the trial fields locally. WD07 still parses signed zero and its unit vocabulary is unchanged. An explicit unsigned zero is a boundary control only.
- [Controls](test_quantity_review.py) exercise a one-unit change at the 24th fractional digit, invalid units and types, signed zero, source substitutions and reversed bounds. A reversed literal interval satisfies the structural JSON schema but fails during profile construction. A reversed interval from facts produces an invalid-evidence finding during evaluation.

The allowance and cap are demonstration assumptions. This exercise leaves the original 25 rules, decision points, AGES examples and historical outcomes unchanged. Extending it to other layouts, measurement results or release decisions requires a separately reviewed basis.
