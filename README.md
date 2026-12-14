# Client Review Triage

Turn timestamped editor feedback into a revision list and flag conflicting instructions.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Each note has a nonnegative integer second, an asset, and an instruction. Exact matches at a second and asset are combined, ignoring extra whitespace and capitalization. Distinct instructions at the same second and asset are flagged for review. A flag can indicate either a conflict or two compatible requests.

## Use in Claude

Upload the matching ZIP as a custom skill, then enable it. Use the prompt in SKILL.md.
