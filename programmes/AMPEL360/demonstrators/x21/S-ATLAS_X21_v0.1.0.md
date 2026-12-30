[Report index](../../docs/REPORTS.md) · [PDF edition](S-ATLAS_X21_v0.1.0.pdf)

# Reassessing a rejected bracket

**S-ATLAS / AMPEL360 · X21 0.1.0 · SNS 21-50 · G1 · Synthetic study · 16 December 2026**

On three standard aircraft, the lighter proposal exceeds the cabin floor vibration limit. Two further aircraft already have a different cabin interface. AGES retrieves the rejected proposal and requests a fresh calculation against the same requirement.

## 1. Results

| Series | Serial numbers (MSN) | Stack · G1 layout | Peak with allowance (m/s²) | Frequency (Hz) | Margin (m/s²) | Verdict and disposition |
| --- | --- | --- | ---: | ---: | ---: | --- |
| STD | 001–003 | L · 597 | 0.388 | 54 | −0.138 | **FAIL** · Retained in the CLDB |
| STD | 001–003 | I · 682 | 0.157 | 45 | +0.093 | **PASS** · STD draft |
| CUSTOM | 004–005 | L · 597 | 0.202 | 45 | +0.048 | **PASS** · CUSTOM draft |
| CUSTOM | 004–005 | I · 682 | 0.046 | 45 | +0.204 | **PASS** · Reserve option |

The margin equals the 0.250 m/s² limit minus the peak including the allowance. MSN stands for manufacturer serial number. The serial numbers, interfaces and requirement are simulated.

### What changes under the same excitation?

**Each verdict applies to its cabin configuration.** Assessment `X21-002` remains a failure for L on the STD series, with 16 frequencies above the limit. The new assessment `X21-010` passes at all 31 points on the CUSTOM series. The hashes for stack L and the requirement are identical across the two cases.

We chose the lightest bracket among the eligible options. Bracket 597 weighs **6.942 g less** than bracket 682. For CUSTOM, the model gives stack I a larger margin. A different priority could therefore change the selection.

![Vertical RMS acceleration including the allowance for all four combinations from 45 to 75 Hz. L on the STD series exceeds 0.250 m/s² from 45 to 60 Hz.](assets/x21-vibration.png)

#### Data for the original page 1 chart

The table gives vertical RMS acceleration in m/s², including the allowance, at each excitation frequency. The lines in the original chart connect the 31 points in each series. Bold values exceed the **0.250 m/s²** threshold.

| Frequency (Hz) | L · STD | I · STD | L · CUSTOM | I · CUSTOM |
| ---: | ---: | ---: | ---: | ---: |
| 45 | **0.266113** | 0.157451 | 0.201951 | 0.046106 |
| 46 | **0.274346** | 0.142013 | 0.200812 | 0.044493 |
| 47 | **0.284952** | 0.125698 | 0.199469 | 0.042853 |
| 48 | **0.297941** | 0.110542 | 0.197761 | 0.041204 |
| 49 | **0.313217** | 0.097322 | 0.195538 | 0.039564 |
| 50 | **0.330423** | 0.086110 | 0.192671 | 0.037949 |
| 51 | **0.348691** | 0.076692 | 0.189069 | 0.036372 |
| 52 | **0.366339** | 0.068784 | 0.184689 | 0.034842 |
| 53 | **0.380648** | 0.062114 | 0.179544 | 0.033367 |
| 54 | **0.388123** | 0.056452 | 0.173700 | 0.031953 |
| 55 | **0.385635** | 0.051610 | 0.167269 | 0.030603 |
| 56 | **0.372103** | 0.047438 | 0.160394 | 0.029318 |
| 57 | **0.349321** | 0.043817 | 0.153229 | 0.028098 |
| 58 | **0.320995** | 0.040651 | 0.145929 | 0.026942 |
| 59 | **0.290926** | 0.037867 | 0.138631 | 0.025849 |
| 60 | **0.261831** | 0.035402 | 0.131452 | 0.024816 |
| 61 | 0.235167 | 0.033208 | 0.124483 | 0.023841 |
| 62 | 0.211465 | 0.031246 | 0.117791 | 0.022921 |
| 63 | 0.190728 | 0.029481 | 0.111419 | 0.022053 |
| 64 | 0.172710 | 0.027888 | 0.105392 | 0.021235 |
| 65 | 0.157081 | 0.026443 | 0.099721 | 0.020462 |
| 66 | 0.143504 | 0.025128 | 0.094406 | 0.019733 |
| 67 | 0.131670 | 0.023927 | 0.089437 | 0.019044 |
| 68 | 0.121312 | 0.022826 | 0.084802 | 0.018394 |
| 69 | 0.112204 | 0.021814 | 0.080483 | 0.017779 |
| 70 | 0.104157 | 0.020881 | 0.076462 | 0.017198 |
| 71 | 0.097014 | 0.020019 | 0.072718 | 0.016647 |
| 72 | 0.090642 | 0.019219 | 0.069232 | 0.016126 |
| 73 | 0.084935 | 0.018477 | 0.065985 | 0.015631 |
| 74 | 0.079801 | 0.017786 | 0.062960 | 0.015162 |
| 75 | 0.075164 | 0.017141 | 0.060137 | 0.014717 |

The values in the table are rounded to six decimal places. The four JSON files in the X21 0.2.0 package match the responses from study 0.1.0 byte for byte. The `upper_m_s2` field contains the values plotted in the chart.

[L · STD curve](output/engineering/STD_STACK-L.json) · [I · STD curve](output/engineering/STD_STACK-I.json) · [L · CUSTOM curve](output/engineering/CUSTOM_STACK-L.json) · [I · CUSTOM curve](output/engineering/CUSTOM_STACK-I.json)

## 2. Engineering

### Two modifications per alternative

Both proposals start from `PACK-REF-00`. Each replaces the bracket first and its support second. The second modification depends on the first. The customisation affects the cabin-side structure and is independent of both stacks.

| Item | STACK-L · revision 01 | STACK-I · revision 01 |
| --- | --- | --- |
| 1. Bracket | `MOD-2150-L1` · `SIM-2150-597` | `MOD-2150-I1` · `SIM-2150-682` |
| G1 layout | `1010101001` | `0101010101` |
| Bracket mass | 155.689 g | 162.631 g |
| Deflection | 0.548742 mm | 0.533219 mm |
| Stress | 95.40 MPa | 90.50 MPa |
| 2. Support | `MOD-2150-L2` · `SUP-L` | `MOD-2150-I2` · `SUP-I` |
| Stiffness | 1.40 MN/m | 0.40 MN/m |
| Damping | 850 N·s/m | 700 N·s/m |

Both brackets lie on the Pareto front for scenario A of the G1 study. They meet the synthetic limits of 0.550 mm and 140 MPa. The original static check covers the bracket alone. The support and the complete installation would require separate checks.

### Which requirement can block the change?

1. **Comfort requirement · `REQ-COMF-21-50-001` · rev. 01**
   At `FLOOR-P01-Z`, vertical RMS acceleration without frequency weighting and with a 10% allowance must remain at or below 0.250 m/s² at each integer frequency from 45 to 75 Hz. One exceedance rules out the proposal in that context.
2. **Dynamic model · `VIB-2DOF-21-50` · rev. 01**
   The model couples a 20 kg equivalent pack mass plus the bracket to a floor modal mass of 60 kg. A sinusoidal force of 5 N RMS excites the pack at one frequency at a time. The analysis covers 4 combinations and 124 responses.
3. **New interface for MSN 004–005 · `CR-002`**
   The equivalent floor damping increases from 2,200 to 11,000 N·s/m. Floor mass and stiffness remain constant at 60 kg and 4 MN/m respectively. `CAB-ISO` is an internal identifier. The study assumes that the customer aircraft already have the damping treatment installed.

At 54 Hz, L with `CAB-STD` produces 0.352839 m/s² RMS. Multiplying by 1.10 gives 0.388123 m/s². The margin is therefore 0.250000 − 0.388123 = −0.138123 m/s². The calculation uses unrounded values.

### What remains to be demonstrated?

The values test the data exchange. Aircraft measurements, perceived comfort, other vibration sources, acoustics and structural qualification are outside the scope of this study. The mass saving applies to the bracket alone. The system-level effects on mass, cost and energy use remain to be calculated.

## 3. Exchange contract

### Who makes the decision and who retains the evidence?

Engineering sources control requirements, configurations and results. The **Common Latent Database (CLDB)** also indexes rejected alternatives. The **Common Source Data Base (CSDB)** manages draft Data Modules and their applicability.

### Exchanges in the S-ATLAS/X21/0.1.0 profile

| Message | Flow | Content and conditions |
| --- | --- | --- |
| `CHANGE` | CM → CLDB | Baseline, change, interface and serial numbers. The series must have no serial numbers in common. |
| `REACTIVATION` | CLDB → V&V | Stack identity, reason for rejection and changed context. Requires a new calculation. |
| `ASSESSMENT` | V&V → CLDB | Reference to the full response, requirement, margin and verdict. This also applies to a FAIL. |
| `REVIEW` | CLDB → CM | Eligible options and a recommendation based on the stated objective. |
| `DISPOSITION` | CM → CLDB | Configuration management records the selection and exclusions for the series. |
| `DRAFT_REQUEST` | CM → CSDB | Requires a PASS and a consistent disposition covering the same revisions, options and serial numbers. |
| `RECEIPT` | CSDB → CLDB | List and hashes of created, retained and archived XML files. Status is `unverified`. |

CM stands for configuration management. V&V stands for verification and validation. The 15 events include references to source revisions, SHA-256 hashes and links to preceding events.

### How AGES retrieves proposal L

1. **Rejection for STD · `X21-002` and `X21-005`**
   The CLDB retains the assessment of L with its margin of −0.138123 m/s², the link to the calculation data and the rejection decision. Only I enters request `X21-006`.
2. **Reactivation · `X21-008` and `X21-009`**
   Request `CR-002` changes the interface. AGES queries the `latent` view using the stack and rule hashes. It links the original verdict to the new context and asks V&V to repeat the analysis.
3. **New decision · `X21-010` and `X21-013` to `X21-015`**
   L passes with a margin of +0.048049 m/s². The simulated disposition for serial numbers 004–005 permits drafting. The receipt closes the exchange.

**Limits of autonomy.** AGES can propose a review. Only a simulated external disposition enables drafting. No event authorises publication or changes to engineering sources.

## 4. Data Modules

### What applies to each aircraft?

The ACT defines product attributes. The PCT maps each serial number to a series, support and interface. All three values must match to select the descriptive modules for a variant.

| Serial numbers | Series | DM selection | Text in the 21-50 draft |
| --- | --- | --- | --- |
| 001–003 | STD | Variant A · `SUP-I` · `CAB-STD` | “The cooling pack has bracket SIM-2150-682 and support SUP-I.” |
| 004–005 | CUSTOM | Variant B · `SUP-L` · `CAB-ISO` | “The cooling pack has bracket SIM-2150-597 and support SUP-L.” |

### Where does the change propagate?

The codes in the table include the full `AMPEL360-` prefix. The links open the XML files for the X21 0.1.0 report.

| Item | Data Module Code (DMC) | Effect |
| --- | --- | --- |
| 21-50 · A | [AMPEL360-A-21-50-0100-00A-040A-A](prior/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-01_EN-US.XML) | Bracket, support and interface for STD. |
| 21-50 · B | [AMPEL360-B-21-50-0100-00A-040A-A](prior/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-01_EN-US.XML) | Bracket, support and interface for CUSTOM. |
| 21-90 · A | [AMPEL360-A-21-90-0000-00A-042A-A](prior/DMC-AMPEL360-A-21-90-0000-00A-042A-A_000-01_EN-US.XML) | STD vibration transmission path, with a reference to module 21-50 A. |
| 21-90 · B | [AMPEL360-B-21-90-0000-00A-042A-A](prior/DMC-AMPEL360-B-21-90-0000-00A-042A-A_000-01_EN-US.XML) | CUSTOM vibration transmission path, with a reference to module 21-50 B. |
| 21-20 | [AMPEL360-A-21-20-0000-00A-042A-A](prior/DMC-AMPEL360-A-21-20-0000-00A-042A-A_000-01_EN-US.XML) | Common air distribution. The ducts and the file hash remain unchanged. |
| ACT | [AMPEL360-A-00-00-0000-00A-00WA-D](prior/DMC-AMPEL360-A-00-00-0000-00A-00WA-D_000-01_EN-US.XML) | Defines `SerialNo`, `series`, `mountCode` and `cabinConfig`. The work version remains `000-01`. |
| PCT | [AMPEL360-A-00-00-0000-00A-00PA-D](prior/DMC-AMPEL360-A-00-00-0000-00A-00PA-D_000-02_EN-US.XML) | Archived [version 000-01](output/csdb/history/DMC-AMPEL360-A-00-00-0000-00A-00PA-D_000-01_EN-US.XML) covers three aircraft. Current version 000-02 covers all five. |

### Checks on the delivered files

Seven current XML files and one historical PCT passed validation against the S1000D Issue 6 XSDs. For each serial number, the independent check identified exactly one 21-50 and 21-90 pair plus the common 21-20 module. The three original aircraft retained their module assignments.

### Limits of verification

The verifier ran **1,824 structural checks** from the default BREX, including empty selections, with no errors. It excluded 224 cases outside the relevant context and left 13 textual rules per XML file for manual review. The project BREX and the technical and editorial checks remain to be defined.

The project codes and enterprise code `ZZZZZ` are illustrative. All XML files are `unverified` drafts with no authorisation for operational use. In the complete package, `output/trace.csv` summarises the selections and `checks/` contains the results.

> **Version note.** The checks above apply to the original X21 0.1.0 report. The [X21 0.2.0 demonstrator](README.md) retains the eight XML files from the earlier study and adds two revised 21-50 descriptions. The [Issue 6 verification report](checks/issue6.json) documents the XML check counts for the later version separately.
