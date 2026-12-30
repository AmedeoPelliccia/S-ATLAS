# WD05 · Synthetic 21-50 payloads

These are real files with synthetic content. The bytes exercise exchange integrity, scope and provenance. The example grants no manufacturing, installation, certification or publication authority.

## What the audit can compare

The 67 bindings contain 72 files for 35 knowledge assets in 15 packages. There are 38 distinct byte sequences. The count includes a native JSON frame model and a generated STEP wireframe for each of the three geometry bindings. Each of the two exporter bindings includes both Python source and build metadata. Every other binding carries one file.

| TCN ending | Content | Expected relationship |
| --- | --- | --- |
| 01 and 07 | `TB0001.json` and `TB0001.step` | Identical geometry and wireframe bytes across correction |
| 02 and 08 | `export_step.py` and `FT0001.json` | Identical generation method and settings |
| 03 and 09 | `PB0001.csv` | Same engineering BOM revision 04. The first extract selects CAB-STD and the second selects CAB-ISO. |
| 06 and 12 | `MB0001.json` | CAB-ISO is required in both exchanges. The load receiver XBM-5300-02 differs from the assembly parent ASSY-2150-02. |
| 41, 51, 56 and 67 | `BH0002.json` | One disposition at revision 01 for the mock CUSTOM installation on MSN 004, serial BRK-004. All four copies have identical bytes. |

JSON payloads use sorted keys, compact separators and UTF-8 without a trailing newline. CSV uses UTF-8 and LF line endings. STEP uses ASCII and a fixed demonstration header. Hash the files exactly as delivered. Reformatting a file changes the signed evidence even when its interpretation appears unchanged.

## Geometry check

The source model encodes the G1 layout 597 centreline graph. Its 12 nodes in millimetres connect ten rails, six posts and ribs R01, R03, R05, R07 and R10. The wireframe retains line geometry. Section dimensions remain in JSON. Solid geometry, manufacturing tolerances and native vendor CAD are outside this fixture.

After verifying the package and independently reviewing the exporter, an optional isolated replay can place the trusted copies of the model and script in a new empty directory and run the following command.

```sh
python export_step.py TB0001.json replay.step
```

Compare the output bytes with `TB0001.step`. Receipt verification never needs to execute delivered code. During preparation, an in-memory replay produced identical bytes. Open CASCADE through OCP 7.9.3.1 imported one shape and recovered all 21 source segments with matching endpoint coordinates to six decimal places in millimetres. This check covers the centreline transfer only.

## Source and limits

The example follows the WD04 register and application note. The pinned AMPEL360 study supplies the [G1 dimensions](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/Experimental-Programme/AMPEL360/demonstrators/cldb/evidence/model.json), [member ordering](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/Experimental-Programme/AMPEL360/demonstrators/cldb/reference/frame.py), [comfort study](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/Experimental-Programme/AMPEL360/demonstrators/x21/COMFORT.md) and [load path](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/Experimental-Programme/AMPEL360/demonstrators/x21/output/load_path_trace.json).

The predicted responses are rounded historical screening results. The files record open physical verification, unqualified materials, simulated production and an illustrative installation. No solver run, physical test or conformity inspection was performed for this payload set. A valid signature can authenticate the held package while its engineering BOM still conflicts with the required interface.
