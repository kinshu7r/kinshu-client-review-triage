"""Turn timestamped editor feedback into a revision list and flag conflicting instructions."""
import argparse
import json
from pathlib import Path

def run(data):
    groups = {}
    for note in data["notes"]:
        second, asset, instruction = note["second"], note["asset"].strip(), note["instruction"].strip()
        if type(second) is not int or second < 0 or not asset or not instruction:
            raise ValueError("provide a nonnegative second, asset and instruction")
        group = groups.setdefault((second, asset), {})
        key = " ".join(instruction.split()).casefold()
        group.setdefault(key, instruction)
    return {"revisions": [{"second": second, "asset": asset, "instructions": list(notes.values()),
                           "review_required": len(notes) > 1}
                          for (second, asset), notes in sorted(groups.items())]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
