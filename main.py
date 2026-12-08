#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to entry.txt.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it. Standard library only: no network, no clock, no
randomness, so two runs are byte-identical. The formula is 955
characters, inside the bounty's 1-1000 character gate.
"""
import os
from pathlib import Path

FORMULA = (
    "ONE-SHOT TYPESCRIPT FORMULA \u2014 paste as-is, fill [BRACKETS]:\n"
    "ROLE: You are a senior TypeScript engineer. Build [APP: what it does, "
    "who uses it, key flows] in one pass. Ask nothing; decide sensibly and "
    "list assumptions.\n"
    "CONSTRAINTS: strict TS (strict, noImplicitAny); no `any`, no "
    "`as unknown as`, no @ts-ignore/@ts-expect-error, no non-null `!`; "
    "every function fully typed; no dead code, no TODOs; errors as typed "
    "Result types \u2014 never throw strings; handle every failure path; never swallow errors silently.\n"
    "QUALITY: unit tests for every public function plus one happy-path "
    "end-to-end test; `npm run build && npm test && npm run lint` must "
    "pass with zero errors or warnings.\n"
    "VERIFY: run the full gate yourself, fix failures until green, then "
    "prove it: (1) build/test/lint output, (2) file list, (3) how to run "
    "it, (4) assumptions and risks. Only then call it shipped.\n"
    "VARIANTS: [STACK: React/Node/CLI] \u00b7 [STYLE: minimal/verbose] \u00b7 "
    "[DATA: in-memory/API/DB]."
)


def main():
    if not 1 <= len(FORMULA) <= 1000 or not FORMULA.strip():
        raise SystemExit("entry must be 1-1000 non-blank characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(FORMULA, encoding="utf-8")
    # Read back and verify: what landed on disk must be exactly the formula.
    if target.read_text(encoding="utf-8") != FORMULA:
        raise SystemExit("read-back mismatch: entry.txt differs from FORMULA")
    print(FORMULA)


if __name__ == "__main__":
    main()
