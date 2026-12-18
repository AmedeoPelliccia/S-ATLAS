"""Run the programme-independent ontology, bridge and transition checks."""
from argparse import ArgumentParser

from ages_validation import verify_core


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="Skip deliberate mutations")
    verify_core(quick=parser.parse_args().quick)
