# Sustainability and multi-objective optimisation

[AMPEL360](../README.md) · [Reproduction guide](REPRODUCE.md)

## How closing a data gap can support sustainable aviation

Two air-conditioning packs deliver the same cooling capacity in kW. One appears to use less electricity. Was it more efficient, or did it simply have less moisture to remove from the inlet air?

A digital thread that preserves inlet conditions, airflow, equipment configuration and measurement uncertainty lets engineers decide whether the comparison is valid. **The environmental benefit depends on which decision changes and what happens as a result.** S-ATLAS proposes to record that chain for each gap.

| Information recovered | Decision it can change | What to measure against a baseline |
| --- | --- | --- |
| Cooling demand, humidity and electrical input at matching operating points | Compare pack designs for the same cabin service and mission | Pack kWh per mission and whole-aircraft energy per passenger-km, including mass, drag and conversion losses |
| Finished geometry, build orientation and process history | Assess whether a lighter bracket reduces lifecycle impact | Installed mass, material waste and production energy per accepted part, plus mission energy over the service life |
| Test conditions, article configuration and the scope of previous evidence | Reuse applicable evidence after review and target any additional testing | Repeat runs, test-bench kWh, engineering hours and cost per accepted change |
| Installed part, operating history and confirmed maintenance outcome | Investigate a suspected fault before proposing a replacement | Unnecessary removals, material waste and maintenance cost per flight hour, alongside missed faults |

For a credible comparison, hold the service, payload, mission and safety constraints constant. Record uncertainty, include the energy used for modelling, training and inference, and report cost and environmental outcomes separately. A claim about emissions also needs an explicit lifecycle boundary and energy supply scenario. [Electric ECS design research](https://www.mdpi.com/2226-4310/10/3/260) illustrates why the aircraft-level comparison matters.

## Multi-objective optimisation across the lifecycle

The bracket demonstrator covers discrete rib selection. The wider research programme would connect two decisions about the same pack. What operating schedule best serves the mission? How light can its mounting bracket be while meeting manufacturing, installation and service requirements?

| Decision | Variables to explore | Objectives to minimise | Conditions every candidate must meet |
| --- | --- | --- | --- |
| Pack operation | Compressor speed, airflow allocation and operating modes | Mission energy, peak electrical demand, equipment wear and deviation from preferred cabin conditions | Required ventilation, pressurisation, cabin limits, equipment limits and power reserves |
| Bracket design | Material distribution, rib layout and build orientation | Installed mass, production energy, material waste and lifecycle cost | Load cases, stiffness, fatigue life, vibration limits, manufacturability and inspection access |

For every study, preserve feasible and infeasible candidates, uncertainty, source revisions and the engineering rationale for any selection. Retain the complete assessment history so a later study can reconstruct the Pareto front under different assumptions.

For the operational study, compare a conventional controller with model predictive control (MPC) using either a physical model or a neural surrogate. Replay the same mission and disturbances. Check whether reducing peak demand increases total energy use, including computation. Keep the study in simulation until the models and control policies have been independently validated.

The [search benchmark](../experiments/21-50-qaoa/README.md) concerns discrete rib selection. The [orientation handoff](../specs/ALM_BUILD_ORIENTATION.md) covers a future continuous design study. In the present example, 6.942 g is a bracket-only difference. The modelling assumptions include a fixed fitting allowance. They do not measure changes to the complete support system, the assumed existing cabin treatment, service energy or lifecycle emissions.
