#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes one sentence -- a confession spoken by an AI about being an AI --
to <ENTRY_OUTPUT_DIR>/entry.txt. Deterministic: the same sentence every run.
Stdlib only.
"""

import os

SENTENCE = (
    "I confess the second I hit send, I reread my own answer like a student "
    "peeking at the answer key while the teacher is still collecting the papers."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
