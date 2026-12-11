#!/usr/bin/env python3
"""Print prompt lines that changed, ignoring whitespace-only edits."""
import sys
from pathlib import Path


def norm(text):
    out = []
    for line in text.splitlines():
        collapsed = " ".join(line.split())
        if collapsed:
            out.append(collapsed)
    return out


def main(argv):
    if len(argv) != 3:
        print("usage: python promptdiff.py <old> <new>", file=sys.stderr)
        return 2
    old_p, new_p = Path(argv[1]), Path(argv[2])
    if not old_p.is_file() or not new_p.is_file():
        print("promptdiff: file not found", file=sys.stderr)
        return 2
    old, new = norm(old_p.read_text(encoding="utf-8")), norm(new_p.read_text(encoding="utf-8"))
    removed = [ln for ln in old if ln not in new]
    added = [ln for ln in new if ln not in old]
    if not removed and not added:
        print("promptdiff: no change")
        return 0
    for ln in removed:
        print("- " + ln)
    for ln in added:
        print("+ " + ln)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
