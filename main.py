#!/usr/bin/env python3
"""The funniest thing a phone would say if it could talk.

Writes one line, in the phone's own voice, to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR env var, else /output).
"""

import os

# One clear idea: the phone has survived everything its owner blames it
# for, and the owner is the clumsy one. Setup: the drop and the gasp.
# Turn: the phone is the survivor, the owner is the hazard, and the
# toddler is the final insult.
ENTRY = (
    "You drop me face-first on concrete, then gasp like I'm the clumsy "
    "one, even though I've survived forty-seven falls, a toilet, and a "
    "pocket full of keys, and you still hand me to the toddler."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
