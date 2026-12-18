"""Reproduce the 21-50 lifecycle studies against a caller-supplied WD05 anchor."""
import argparse
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
CORE = HERE.parents[2] / "System-of-Systems"


def run(directory, *args):
    print(f"\n[{directory.name}] {' '.join(args)}", flush=True)
    subprocess.run([sys.executable, "-B", *args], cwd=directory, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--anchor-sha256", required=True, help="expected WD05 anchor digest")
    args = parser.parse_args()
    pin = ("--anchor-sha256", args.anchor_sha256)
    tests = ("-m", "unittest", "-q")
    baseline = HERE / "wd05-21-50"
    run(baseline, "verify05.py", *pin)
    run(baseline, *tests)
    run(CORE / "Lifecycle-Business-Rules", *tests)
    for edition in ("06", "07"):
        case = HERE / f"wd{edition}-21-50"
        for script in ("replay", "impact"):
            run(case, f"{script}{edition}.py", *pin, "--check")
        if edition == "07":
            run(case, "indexes07.py")
        run(case, *tests)
    run(HERE / "wd08-21-50", *tests)
    run(HERE / "ages-21-50", "verify.py")
    print("\n21-50 checks complete. Synthetic evidence only. No release.")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(exc.returncode)
