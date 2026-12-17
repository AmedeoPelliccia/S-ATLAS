# Static tip displacement · archived study

**Source and limits.** The [CLDB 0.1.0 demonstrator](https://github.com/AmedeoPelliccia/S-ATLAS/tree/f6791c4ddaf53d6ec09f4f2bde05f02e9a31fcbb/Experimental-Programme/AMPEL360/demonstrators/cldb) contains the archived synthetic frame study AGES-21-50-001. This small, unsigned extract retains two candidate frames and two study conditions. The WD05 signatures do not cover the extract. These are model predictions for the G1 family. They supply no evidence of an installed article, measured response or authority to release.

| Revision | Load factor | Layout | Predicted tip in mm | Limit in mm | Archived displacement check |
| --- | ---: | ---: | ---: | ---: | --- |
| G1-A | 1 | 597 | 0.5487423596267665 | 0.550 | PASS |
| G1-A | 1 | 682 | 0.5332191242312643 | 0.550 | PASS |
| G1-C | 1.15 | 597 | 0.6310537135707817 | 0.550 | FAIL |
| G1-C | 1.15 | 682 | 0.613201992865954 | 0.550 | FAIL |

Use [deflection.json](deflection.json) for the comparison. The source values are preserved at their recorded decimal precision. Decimal decoding avoids an additional binary approximation. The original solver's numerical precision remains unchanged. The event limit 0.55 is expressed as 0.550 without changing its value. No tip value is rounded for comparison. The acceptance boundary is inclusive. A failed displacement check can be recorded in a valid exchange.

## Reproduction

Run `python -B project.py` from this directory. The script checks the pinned [source excerpts](excerpts.json), reconstructs all four comparison rows and checks byte equality with the saved projection. Run `python -B project.py --source-root PATH_TO_CLDB` with a separate copy of the archived demonstrator to verify each original file digest and each selected line. Preserve line endings.

- The original `events/A.json` and `events/C.json` supply the scope, model revision, new revision, load factor, units and limit. Both complete files are stored as text with original line endings.
- Each `evidence/results/verdict_*.jsonl` row identifies its response by context and the ten geometry bits ordered least significant bit first. The displacement reason alone supplies the expected result. The full Pareto classification is outside this check.
- The response row's `values.tip` supplies the prediction. Lines 598 and 683 are numbered from one. The complete file digest and the selected row digest refer to the original bytes, including terminal line breaks. The expected outcome is a comparison oracle and must be kept out of the rule operands.

## Other quantities

The [vibration study](https://github.com/AmedeoPelliccia/S-ATLAS/blob/f6791c4ddaf53d6ec09f4f2bde05f02e9a31fcbb/Experimental-Programme/AMPEL360/demonstrators/x21/COMFORT.md) defines a separate criterion for upper unweighted vertical acceleration RMS at FLOOR-P01-Z. The limit is 0.250 m/s² for each of 31 integer tones from 45 through 75 Hz. The largest of those upper RMS values is distinct from an instantaneous waveform peak.

The [cooling handoff](https://github.com/AmedeoPelliccia/S-ATLAS/blob/f6791c4ddaf53d6ec09f4f2bde05f02e9a31fcbb/Experimental-Programme/AMPEL360/specs/X21_COOLING_HANDOFF.md) calls for an agreed humidity definition, unit, plane and uncertainty treatment. It supplies no numeric tolerance for acceptance. The [neural study](https://github.com/AmedeoPelliccia/S-ATLAS/blob/f6791c4ddaf53d6ec09f4f2bde05f02e9a31fcbb/Experimental-Programme/AMPEL360/experiments/21-50-neural-humidity/run.py) uses grams of water per kilogram of dry air. A relative-humidity percentage cannot be substituted for that ratio. Any example band used to test the interpreter has no contractual force.
