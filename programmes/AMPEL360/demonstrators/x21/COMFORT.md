# Comfort screen for the 21-50 exchange demonstrator

**Synthetic engineering experiment.** The inputs and the acceptance boundary were chosen to exercise both branches of a decision. They have no regulatory status. The result is a screen for a single vibration metric at a single location, with no claim about overall passenger comfort, structural qualification or fitness for installation.

## The question

Can a previously rejected modification stack satisfy the **same** comfort requirement when the customer configuration changes the vibration path on the cabin side? A second stack remains available as a control in both cabin configurations.

The prior G1 static study supplies the identities and bracket-only masses. Both layouts are on the Pareto front of the same original scenario A.

| Stack at revision 01 | G1 layout | Bracket mass | Static tip in A | Support path | Effective stiffness | Effective damping |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| STACK-L | 597 | 155.689 g | 0.548742 mm | SUP-L 01 | 1,400,000 N/m | 850 N·s/m |
| STACK-I | 682 | 162.631 g | 0.533219 mm | SUP-I 01 | 400,000 N/m | 700 N·s/m |

The static comparison used the 0.550 mm tip limit, a 140 MPa nominal stress limit and the G1 access checks. These are archived results for individual frames. The support properties in the new vibration screen are independent assumptions for the complete local mounting path. No dynamic transfer coefficient was inferred from the static tip displacements. The static check does not cover the added support or installed assembly.

## Input and acceptance contract

- **REQ-COMF-21-50-001, revision 01.** At the local cabin floor position FLOOR-P01-Z, the upper estimate of unweighted vertical acceleration must be at most **0.250 m/s² RMS** at every specified operating point. Missing coverage or inconsistent units or sensor identifiers must stop the assessment.
- **VIB-2DOF-21-50, revision 01.** The source is a sinusoidal vertical force of 5 N RMS acting on an equivalent 20 kg pack plus the stated bracket mass. Evaluate each integer frequency from 45 through 75 Hz separately, for 31 steady operating points. The resulting maximum covers only those 31 tones. No tones are summed.
- **Amplitude allowance.** Apply a 10% upward allowance to the excitation amplitude. Linearity makes this equivalent to multiplying each acceleration by 1.10. This allowance addresses only force amplitude, with no statistical interpretation or coverage of uncertain modal parameters.
- **CAB-STD, revision 01.** The local floor coordinate has 60 kg effective mass, 4,000,000 N/m stiffness and 2,200 N·s/m damping to ground.
- **CAB-ISO, revision 01.** The customer interface retains the same effective mass and stiffness and increases damping to 11,000 N·s/m. The exercise assumes this interface is already part of the customer configuration. Neither stack is edited. ISO is a local interface code with no implication of standards compliance.

## Reproducible calculation

For cyclic frequency f, use angular frequency w = 2πf. Let m denote the moving pack plus bracket mass and M the floor modal mass. For the support and floor paths, the complex dynamic coefficients are q = k + i w c and p = K + i w C. The two vertical displacement phasors satisfy

    (q − m w²) Xpack − q Xfloor = F
    −q Xpack + (q + p − M w²) Xfloor = 0

The resulting floor acceleration is

    a_RMS = w² |F q / ((q − m w²)(q + p − M w²) − q²)|
    upper = 1.10 a_RMS
    margin = 0.250 − max(upper)

The input force phasor uses RMS magnitude directly. The implementation checks the relative equilibrium residual at every operating point and compares unrounded values to the limit. A non-negative margin passes the local rule. A failure at any point rejects that stack in that context.

| Stack | Cabin | Governing frequency | Upper RMS (m/s²) | Margin (m/s²) | Failed points | Outcome |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| STACK-L | CAB-STD | 54 Hz | 0.388123 | −0.138123 | 16 / 31 | FAIL |
| STACK-I | CAB-STD | 45 Hz | 0.157451 | +0.092549 | 0 / 31 | PASS |
| STACK-L | CAB-ISO | 45 Hz | 0.201951 | +0.048049 | 0 / 31 | PASS |
| STACK-I | CAB-ISO | 45 Hz | 0.046106 | +0.203894 | 0 / 31 | PASS |

STACK-L exceeds the limit at 45–60 Hz inclusive in CAB-STD. Its rejection in that interface remains valid after reactivation. Both candidates pass in CAB-ISO. If minimum bracket-only mass is the declared preference among feasible options, STACK-L saves 6.942 g per bracket. STACK-I retains the larger vibration margin. This comparison excludes the mass, cost and integration effects of the support and cabin hardware.

## Evidence boundary

Run `python comfort.py` from the directory containing the module to print the four summaries. The module uses only the Python standard library. The `response` function computes physical values from the stack, interface and model. The `evaluate` function applies the requirement to a response. The `assess` function performs both steps. Separate hashes identify the physical context and the rule. A different cabin interface requires a new physical response. An unchanged response may be assessed under a different compatible rule only after evidence checks.

The model omits broadband excitation, simultaneous harmonics, transients, acoustics, seat transmissibility, human weighting, multimode coupling and changes in structural loading. A change to a real support would require new installation-level analyses and tests. The program returns a calculated verdict only. Authority, applicability and publication decisions remain separate.
