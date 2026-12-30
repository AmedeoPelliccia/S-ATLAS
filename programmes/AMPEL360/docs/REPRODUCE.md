# Local reproduction

[AMPEL360](../README.md) · [Test boundaries](CLDB.md) · [X21 profile](../demonstrators/x21/README.md)

Run each block from the `Experimental-Programme/AMPEL360/` directory unless a different directory is specified. Use a fresh copy. The recorded core tests used CPython 3.13.2, SQLite 3.45.3 with JSON support and Windows. Python 3.10+ and SQLite 3.38+ with JSON support suffice for the core profiles. Keep assertions enabled, preserve original file bytes and create separate environments for optional dependencies.

## CLDB 0.1.0

```sh
python demonstrators/cldb/ages_cldb.py inspect
python demonstrators/cldb/ages_cldb.py history --id 869
python demonstrators/cldb/ages_cldb.py review --scenario C
python demonstrators/cldb/validate.py
```

The first three commands read the supplied snapshot. The validation suite builds temporary copies, checks the results against the archived evidence and reports `PASS 50 checks`. To exercise the event rules yourself, use a new filename for the working copy.

```sh
python demonstrators/cldb/ages_cldb.py build --db trial.sqlite
python demonstrators/cldb/ages_cldb.py scan --db trial.sqlite --folder demonstrators/cldb/events
python demonstrators/cldb/ages_cldb.py inspect --db trial.sqlite
python demonstrators/cldb/ages_cldb.py scan --db trial.sqlite --folder demonstrators/cldb/events
```

The first scan recognises A–C and processes D–F. The working copy now contains four proposals in total. Running the scan again returns six `REPLAY` results and leaves the proposal count unchanged.


[Archived checks](../demonstrators/cldb/reports/validation.json) · [Data dictionary](../demonstrators/cldb/reports/dictionary.csv) · [SQL queries](../demonstrators/cldb/queries.sql)

## Conditional reactivation

~~~sh
python experiments/21-50-windows/check_projection.py
python experiments/21-50-windows/reactivate.py --previous 1 --factor 1 --previous-damping 2200 --damping 11000
python experiments/21-50-windows/reactivate.py --previous 1 --factor 1.003 --damping 11000
python experiments/21-50-windows/reactivate.py --previous 1.146 --factor 1.147
python experiments/21-50-windows/reactivate.py --audit
python experiments/21-50-windows/windows.py trial_windows
~~~

The projection compares 3,584 relationships in A, 107 intervals and 221 fronts. The first two event examples reopen and then withdraw a review of 597. The third places 921 on the front and removes 933. The audit checks the vibration thresholds and deliberately reduces the retained frequencies to expose false acceptances. The last command requires a new output directory and performs 226,304 static model evaluations.

[Recorded audit](../experiments/21-50-windows/derived/activation.json) · [Numerical verification](../experiments/21-50-windows/derived/summary.json) · [Method and assumptions](../experiments/21-50-windows/README.md)

## X21 exchange and publication

Use a virtual environment. The main replay needs jsonschema. The requirements also install lxml for the optional S1000D check.

~~~sh
python -m pip install -r demonstrators/x21/requirements.txt
python demonstrators/x21/verify.py
python demonstrators/x21/portable/verify_replay.py demonstrators/x21
~~~

Expect 50 exchange tests, 37 relationship tests and 15 XML mutation tests. The portable replay checks the 10 XML documents against the saved outputs. It writes its local verification report in the portable folder. The 102 checks are distinct from the CLDB suite.

### Numerical portability

During assembly of the navigator on Linux, the strict archived replay reported `REPLAY_MISMATCH`. In the response or its bounds, 17 of 124 frequency points differed by less than 5.6 × 10⁻¹⁷ m/s². Keep the original snapshot intact. Build in a new directory and test that directory separately.

~~~sh
cd demonstrators/x21
python -B exchange.py build trial
python -B verify.py trial
~~~

The fresh run passed 102 checks. All ten XML files and the decisions matched the archive. This is a separate result from strict equality of every intermediate number.

The [optional Issue 6 instructions](../demonstrators/x21/README.md#optional-offline-validation-against-s1000d-issue-6) describe the external schema set, Default BREX file and separate negative control. Run those commands from the X21 directory. The supplied checksums identify prior validation runs. Rechecking those hashes alone does not run schema validation.

## System 21 planning study

~~~sh
python studies/system-21/validate.py
~~~

Expect ten SNS entries, 70 mapped handoffs, 30 local record tests and one propagation case. The [study](../studies/system-21/README.md) uses synthetic metadata. A live cross-tool round trip remains open.

## Original AGES study and numerical experiments

- For the original bracket replay, extract [the independent study archive](../S-ATLAS_21-50_AGES.zip) into a separate directory and follow the [benchmark instructions](../experiments/21-50-qaoa/README.md#replay-the-evidence). Basic evidence replay uses the standard library. The numerical benchmark has its own pinned dependencies.
- For the humidity estimator, use a separate working copy of the [neural experiment](../experiments/21-50-neural-humidity/README.md). Its script writes results locally. The included reference files preserve the original comparison.
- Timings, numerical libraries and hashes can vary across platforms. Compare the reported tolerances, membership and failure reasons before interpreting differences.


## File integrity and scope

The supplied Git attributes preserve bytes in the archived demonstrations. Keep the corresponding attributes when moving the studies into another repository. The CLDB file at `reference/SHA256.txt` records the original study inputs. Use the manifest inside the [English AGES archive](../S-ATLAS_21-50_AGES.zip) to verify this edition. The README, report generator and PDF were translated. All numerical data, model inputs and solver files retain their original bytes. The manifest at the top of the CLDB folder covers the actual CLDB distribution. These hashes detect differences from the packaged references. They do not authenticate an engineering authority.

Use the [architecture guide](../../../System-of-Systems/docs/ARCHITECTURE.md) for role boundaries. The simulated replays do not model approval credentials or release any files into a live CSDB.
