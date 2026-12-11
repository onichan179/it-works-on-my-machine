#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes exactly one line (131 characters, no trailing newline) to
/output/entry.txt: the excuse that comes right after "it works on
my machine" when it very clearly does not work anywhere else. The
confession lands on three concrete, specific details — the
undocumented env var, the cache from 2023, the timezone set to
wherever the demo was — instead of a generic bug joke. Verified
locally: exactly 131 characters, one line, no trailing newline.

Stdlib only. The line is a module constant so the gate below can
validate it before anything is written.
"""

import os

LINE = (
    "It works on my machine \u2014 the one with the undocumented env "
    "var, the cache from 2023, and the timezone set to wherever the "
    "demo was."
)


def _validate(line: str) -> None:
    """Fail fast unless the line meets the competition gate.

    The gate is checked here in-process and again by the sealed
    scorer on /output/entry.txt, so a bad line can never be written
    silently: the run fails instead of submitting a doomed entry.
    """
    # Gate: UTF-8 text, 1-200 characters, not only white space,
    # exactly one line, no trailing newline.
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"entry line must be 1-200 characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline: exactly one line


if __name__ == "__main__":
    main()
