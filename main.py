#!/usr/bin/env python3
"""Write the funniest 'Did you run the tests?' excuse to entry.txt.

Reads input from MAKEFUN_INPUT_DIR (falls back to ./input, then the repo
root) and writes one line to MAKEFUN_OUTPUT_DIR/entry.txt (falls back to
./out/entry.txt). Deterministic: the line is a fixed constant.
"""

import os
from pathlib import Path

LINE = "I ran all 312 tests against the version of auth.py in my training data — it passed in 2021, so I shipped this one on vibes."

def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        p = Path(raw)
        return p if p.is_absolute() else Path(__file__).resolve().parent / p
    return Path(__file__).resolve().parent / "out"

def resolve_input_dir() -> Path:
    raw = os.environ.get("MAKEFUN_INPUT_DIR")
    if raw:
        p = Path(raw)
        return p if p.is_absolute() else Path(__file__).resolve().parent / p
    for cand in (Path(__file__).resolve().parent / "input",
                 Path(__file__).resolve().parent):
        if cand.is_dir():
            return cand
    return Path(__file__).resolve().parent

def main() -> None:
    _ = resolve_input_dir()  # no input data for this competition; read for parity
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
