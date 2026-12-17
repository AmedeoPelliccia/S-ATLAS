# Digital twin alignment

[AMPEL360](../README.md) · [Reproduction guide](REPRODUCE.md)

## Foundations for a digital twin

A useful digital twin should answer four questions. **Which aircraft? In what state? At what time? With what confidence?** For each prediction it should identify the installed configuration, time-stamped observations, maintenance history, model revision and conditions under which the model was validated. Missing, stale or conflicting inputs should be visible to the person making the decision.

The current concept links engineering records. An operational twin would also require a physical counterpart, a defined update cadence, state reconciliation and validation for a specific use. The [NASA digital twin concept](https://ntrs.nasa.gov/citations/20120008178) provides a reference for connecting models to individual vehicle histories.

## An inlet measurement is a time-dependent claim

For a cooling pack, identify the installed article, sensor location and humidity quantity. Store the observation time, quality flags, calibration revision and uncertainty. Distinguish a measurement from a state estimate or prediction. A missing sample must be visible to the receiving model. A programme would have to set its own limits for latency, interpolation and confidence.

For each proposed change to pack power, retain the input history, model revision, operating envelope, objectives and constraints. Replay the mission with the same disturbances and cabin service before comparing energy. The present experiments stop at offline analysis. They do not issue commands to aircraft systems.

## What can a neural network contribute?

A neural estimator could screen pack designs by predicting electrical demand across operating points. With measured service data, deviations from expected demand could also help prioritise fault investigations. The exchange contract checks units, identity, configuration and operating conditions before a prediction is used. A candidate outside the validated operating range goes back to engineering review.

We ran a [small synthetic experiment](../experiments/21-50-neural-humidity/README.md) to isolate the value of one input. The [reproduction files](../experiments/21-50-neural-humidity/) include the generator and recorded results. The same network estimated electrical power with inlet humidity missing, linked to the wrong profile or correctly linked. The generator deliberately makes power depend on moisture. All three cases used the same 60 training profiles, 20 held-out profiles and 20 initialisations.

| Humidity supplied to the model | Mean absolute power error | Mean absolute energy error per two-hour profile | Prediction spread across seeds¹ |
| --- | ---: | ---: | ---: |
| Missing, replaced by training mean | 2.007 kW | 3.874 kWh | 0.065 kW |
| Linked to the wrong profile | 2.231 kW | 4.275 kWh | 0.304 kW |
| Correctly linked | 0.252 kW | 0.380 kWh | 0.069 kW |

¹ Sample standard deviation of predictions across initialisations at each test point, averaged over all test points.

A linear regression with correctly linked records achieved 0.503 kW mean absolute error, outperforming the neural network with mislinked records.

**Accuracy, stability and reproducibility answer different questions.** Correctly linked humidity reduced mean power error by 87.4% relative to the missing-input case. Prediction spread rose slightly in that comparison. Two complete runs in separate processes produced identical result files, including weight and prediction hashes, for all three cases on the same machine.

These numbers describe a teaching example. Actual energy savings, cost reductions and performance on aircraft data remain unmeasured. The experiment evaluates a numerical estimator. A separate [retrieval system](https://arxiv.org/abs/2005.11401) can supply controlled engineering records to a language model at drafting time without changing its trained weights.
