#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes one line -- a cat's complaint about its human -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt in the grader).

Deterministic: the same line, byte for byte, on every run.
Standard library only; no network, no files besides the output.
"""

import os

LINE = "He moved my warm laptop to type on it, so I sat on his keyboard and deleted his work. Fair trade, honestly."
# 107 characters: inside the gate's 1-140 range, in the 55-80% sweet spot
# of the limit. One concrete detail (the warm laptop), one judgement
# at the end (fair trade) -- a cat's voice, not a person's joke in fur.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
