#!/usr/bin/env python3
"""The End Is Nigh — entry program.

Writes one doomsday prediction line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3 stdlib only.
"""
import os
import re
import sys

LINE = ("April 1, 2030: the world ends when God checks the group chat, "
        "sees nobody laughed at his April Fools' prank, and pulls the "
        "plug out of embarrassment.")

def main():
    # Gate, asserted in the entry program itself:
    # one line, 1-200 UTF-8 chars, not only whitespace,
    # committing to an end-of-the-world day AND a reason.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} outside 1-200"
    assert LINE.strip(), "entry must not be only whitespace"
    assert re.search(
        r"(January|February|March|April|May|June|July|August|September|"
        r"October|November|December) \d{1,2}, \d{4}", LINE
    ), "entry must name a day"
    assert " when " in LINE, "entry must give a reason"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")


if __name__ == "__main__":
    sys.exit(main())
