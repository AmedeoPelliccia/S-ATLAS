# 21-50 cooling capacity and inlet humidity

[AMPEL360](../README.md) · [Reproduction guide](../docs/REPRODUCE.md)

**Status** · Proposed exchange test. The pilot has exercised synthetic metadata and impact checks. End-to-end tool interoperability is open.

## The 21-50 cooling capacity handoff

The wider System 21 study follows an air-conditioning pack from requirements and design through calculation, production records, verification, certification evidence and publication planning.

**Test case.** A supplier reports the expected cooling capacity in kW. The measured inlet humidity differs from the value specified for the required operating point. The value, unit and operating-point identifier are unchanged. Can the receiving system detect the mismatch?

```mermaid
flowchart TD
    R["Required operating conditions"] --> V["Compare conditions and capacity"]
    M["Pack model and prediction"] --> V
    A["Production configuration record"] --> C["Check configuration and deviations"]
    T["Test article and measured conditions"] --> C
    C --> V
    T --> V
    V --> E["Evidence under review"]
    E --> I["21-90 integrated ECS assessment"]
    E --> P["21-50 publication plan"]
    I --> Q["21-90 publication plan"]
```

The contract defines inlet humidity by quantity, unit, measurement location and operating condition. A team can test that contract independently of the full ECS model and reuse it with a different supplier. Each implementation must produce evidence that the receiving tool detected the mismatch.

The test passes when the receiving system can do all four things.

1. Accept a matching record and flag a changed or missing humidity condition, even when the point identifier is unchanged.
2. Keep the affected verification claim open and identify the exact source records and revisions in conflict.
3. Flag the dependent 21-50 and 21-90 publication entries for review. Leave the 21-20 distribution entry untouched when its inputs are demonstrably independent.
4. Trace the proposed publication change back to the requirement, calculation, test article and measured conditions.

The preliminary System 21 study mapped **70 candidate handoffs across ten SNS entries**. Synthetic checks exercised metadata comparisons and change propagation. The stronger test above still requires a real export and reimport. The publication pilot assumes one active product configuration. Its publication scope is P0, the programme’s planning stage for data modules and illustrations.

## Evidence to collect

| Handoff | Fields to keep | Failure to inject |
| --- | --- | --- |
| Requirement to prediction | Required point, capacity definition, airflow, temperature, humidity quantity and measurement plane | Retain the operating-point ID and change humidity |
| Manufacturing record to test | Article identity, incorporated changes, deviations, installation and instrument revision | Substitute a different article revision |
| Test to verification | Measured conditions, timestamps, uncertainty, applicable tolerances, capacity and raw evidence | Keep kW unchanged and omit a required condition |
| Verification to publication plan | Claim ID, open reason, applicability, dependent entries and owners | Drop a dependent 21-90 reference or flag an independent 21-20 entry |

Before an acceptance run, declare the humidity quantity and unit, applicable uncertainty rule, source version, target version and expected outcome. Record exported bytes, received records and the receiver’s decision. If measurement comparability cannot be established, leave the claim open. The [neural experiment](../experiments/21-50-neural-humidity/README.md) illustrates one consequence of mislinked data. It cannot establish that the receiver enforces this contract.

[System 21 map](../studies/system-21/S-ATLAS_21_ECS_v0.1.0.md) · [Inputs](../studies/system-21/synthetic.json) · [Local test results](../studies/system-21/test-results.txt)
