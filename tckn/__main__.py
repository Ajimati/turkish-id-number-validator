"""Command line entry point: python -m tckn ..."""
import argparse
import json
import sys

from . import validate_tckn


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="tckn", description='Turkish ID number (TC Kimlik No) validator')
    parser.add_argument('tckn', help='11 digit number')
    args = parser.parse_args(argv)

    result = validate_tckn(_text(args.tckn))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
