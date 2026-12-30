# 21-50 · What is the value of a correctly linked humidity measurement?

This experiment isolates one consequence of a broken data link. The task is to estimate the electrical power of a fictional cooling pack. The target depends on humidity by construction. The exercise tests what happens when that information is missing or assigned to another profile. It does not measure aircraft efficiency or verify a supplier exchange.

## Reproduce the comparison

Use Python 3.13 in a fresh virtual environment. From this directory run the following commands. The second command overwrites the local results file, so keep the reference copy for comparison.

```sh
python -m pip install -r requirements.txt
python run.py
```

The [recorded run](results.json) contains the synthetic data fingerprint, environment, per-seed errors, iteration counts, convergence warnings and SHA-256 hashes of the trained weights and predictions. The [script](run.py) generates the data locally. No aircraft data, cloud service or language model is involved.

## Design

- **Population** — 80 synthetic profiles of 24 five-minute samples each. Profiles have different operating conditions and a random efficiency offset. The first 60 profiles form the training set. The remaining 20 form the test set. No profile crosses the split.
- **Inputs** — Dry-air mass flow, inlet temperature and humidity ratio expressed in grams of water per kilogram of dry air. The generating function combines a temperature term with an additional moisture load above an arbitrary threshold. The constants, noise, operating ranges and efficiency curve are illustrative. This is not a validated thermodynamic model.
- **Missing** — Replace humidity in both splits with the mean humidity of the training set. This constant preserves the network input shape. An actual controlled workflow should flag the missing measurement.
- **Mislinked** — Rotate the humidity profiles by one position within each split, preserving the time step. Each observation now receives a plausible value from the wrong profile. No data cross the training boundary.
- **Aligned** — Preserve the original pairing. All three conditions use the same targets, retain all 480 test points and use training-only scaling.
- **Estimator** — One hidden layer with 12 tanh units. Fit with L-BFGS and paired initialisation seeds 0 through 19. The 20 seeds measure variation on one fixed split. They do not represent 20 independent fleets.

## Results and controls

| Humidity | Linear regression MAE | Fixed-form estimate MAE | Neural estimator MAE | SD of neural MAE across seeds |
| --- | ---: | ---: | ---: | ---: |
| Missing | 2.141 kW | 2.192 kW | 2.007 kW | 0.0103 kW |
| Mislinked | 2.165 kW | 2.227 kW | 2.231 kW | 0.0284 kW |
| Aligned | 0.503 kW | 0.420 kW | 0.252 kW | 0.0068 kW |

The fixed-form comparison uses the generator’s load equation with a constant coefficient of performance. Linear regression uses the same three inputs. **A simple model with correctly paired records outperformed the neural network with broken links.** The data also favour methods that represent the moisture threshold in the generator. Real comparisons need a calibrated engineering baseline.

Power MAE averages absolute instantaneous errors. Energy MAE first integrates signed power error over each two-hour profile, then averages its absolute magnitude across profiles. Opposite errors can cancel within a profile. Predicted energy error is distinct from energy consumed or saved.

The table reports variability in the **aggregate error**. The [twin study](../../docs/DIGITAL_TWIN_ALIGNMENT.md) reports variability in **individual predictions**, calculated before averaging across test points. These can move in different directions. Against mean imputation, the standard deviation of aggregate MAE fell while the mean pointwise standard deviation rose from 0.065 to 0.069 kW. An accurate average does not guarantee agreement at every operating point.

## Repeatability and limits

A preliminary run reached the 500-iteration cap at a tolerance of 0.00001. We then used a common tolerance of 0.001 and a cap of 3,000 iterations for every case. The reported fits completed without convergence warnings. We repeated seed 0 within each case and reran the full comparison in a separate process. Both full result files were byte-identical in the recorded environment. [Randomness controls](https://scikit-learn.org/stable/common_pitfalls.html#controlling-randomness) and the numerical environment matter. Cross-platform replay has not been tested.

The 87.4% error reduction in the project README uses unrounded means. It depends on the artificial target, fixed split, missing-data policy and model settings. The test deliberately passes invalid records to the estimator to expose the cost of losing context. It does not measure the performance of an automated validation gate, or the benefit of metadata alone.

## Next test on representative data

1. Establish a baseline with independent test campaigns and a calibrated engineering model. Reserve whole articles or campaigns for testing. Compare matched missions under identical service requirements.
2. Vary one condition at a time. Test changed humidity at an unchanged operating-point ID, incompatible units and stale configuration. Record the cases rejected, missed and referred for review.
3. Repeat with several grouped splits. Report error, uncertainty, coverage, inference time and the cost of wrong decisions. Check beyond the training range separately.
4. Test whether a decision actually changes. For an accepted design, compare measured or validated mission energy, mass, drag, test effort and lifecycle cost against the original design. Include the computational overhead of the proposed workflow.

For background on sources of variation, see [Bouthillier et al., Accounting for Variance in Machine Learning Benchmarks](https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html).
