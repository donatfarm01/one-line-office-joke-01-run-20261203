#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

Writes one funny one-line office joke — the daily standup, where the team
stands up to report that it is still sitting on the same task — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: the same bytes every run. No network, no reads outside
this repository.

The joke: a standup meeting's own premise turned against it. The team
stands for fifteen minutes only to announce that nothing has moved —
"standing up" to say "we're still sitting" is the whole punchline, a
deadpan turn on the most repeated ritual of open-plan office life.
"""

import os
import sys

ENTRY = (
    "Our daily standup is fifteen minutes of standing up to say "
    "we're still sitting on the same task."
)


def main() -> int:
    # Gate self-check: the sealed scorer only judges entries of 1-200
    # characters that are not only whitespace. Fail loudly here rather
    # than shipping an entry the gate would refuse.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        print(f"entry invalid: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Pinned by the verification runs (2026-12-03): the entry is exactly
    # 96 characters / 96 bytes. Any edit that changes the line trips this.
    if len(ENTRY.encode("utf-8")) != 96:
        print("entry byte length changed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical to
    # the entry, so a partial write can never silently pass as valid.
    with open(path, "rb") as f:
        if f.read() != ENTRY.encode("utf-8"):
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
