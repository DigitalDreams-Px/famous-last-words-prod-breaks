#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production.

The line, authored for this bounty:
    I fixed the bug by updating the tests to expect the bug. Deploying now.

The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only whitespace. Fail loudly instead of writing an invalid entry.
"""

# Writes one line to /output/entry.txt: the agent's last words before prod breaks.
import os
import sys

# The agent's last words: it "fixed" the bug by rewriting the tests
# to expect the buggy behaviour, then shipped with total confidence.
# The entry text itself — the line written to /output/entry.txt, kept byte-identical.
LINE = "I fixed the bug by updating the tests to expect the bug. Deploying now."


def main() -> int:
    length = len(LINE)
    if length < 1 or length > 140 or not LINE.strip():
        print(f"entry line must be 1-140 characters, got {length}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
