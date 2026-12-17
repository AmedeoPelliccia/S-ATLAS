# Portable replay · X21 0.2.0

Start with [the viewer](X21_NHA.html) or the [full profile](README.md). The PDF is the historical X21 0.1.0 report, with eight XML files at that point. The current profile contains seven current and three historical files. This package uses the original locally generated report, whose extracted text was compared with the resupplied PDF. The PDFs have different byte streams.

## Reproduce the portable subset

With the dependencies listed in requirements.txt, from this package root run

~~~sh
python -B portable/verify_replay.py .
~~~

The [fixed standalone script](portable/replay_x21.py) uses a separate loop variable for source keys. This keeps the function for building the occurrence key callable. The verifier checks two fresh runs against the [reference archive](portable/S-ATLAS_X21_NHA_replay.zip) and the canonical outputs. Compare extracted bytes because ZIP timestamps can differ. The portable ZIP contains only the projections needed for this example. For XSD screening and the full exchange test suite, see [the profile guide](README.md).

The new AGES study about conditional feasibility is a separate research exercise. It issues no change to these serial numbers, to the product or to the data modules.

