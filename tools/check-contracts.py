"""Check public dossier or restricted evidence JSON against the Baghdad schemas."""

import argparse
from pathlib import Path

from baghdad_contracts import PUBLIC_ARTIFACTS, check_public_dossier, check_restricted_file


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--kind", choices=("dossier", "field-case", "field-review"), default="dossier")
    args = parser.parse_args()

    try:
        if args.kind == "dossier":
            check_public_dossier(args.path)
            print(f"Validated {len(PUBLIC_ARTIFACTS)} public Baghdad interfaces")
        else:
            definition = {"field-case": "fieldCase", "field-review": "fieldReview"}[args.kind]
            check_restricted_file(args.path, definition)
            print("Validated restricted Baghdad evidence structure")
    except ImportError:
        parser.exit(1, "Install requirements-ci.txt to check Baghdad contracts\n")
    except (KeyError, OSError, ValueError) as error:
        if args.kind == "dossier":
            parser.exit(1, f"Baghdad contract check: {error}\n")
        parser.exit(1, f"Restricted Baghdad {args.kind} failed structural validation\n")


if __name__ == "__main__":
    main()
