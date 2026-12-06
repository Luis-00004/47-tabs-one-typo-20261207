"""47 Tabs entry.

Writes one line about opening 47 browser tabs to fix a typo to /output/entry.txt.
The line: the typo was 'teh', so I opened 47 tabs to interview every 'the'
in the document about its alibi.
The line is exactly 97 characters, inside the 1-200 gate, written with
no trailing newline so the file is byte-identical to the line itself.
"""

import os

LINE = "The typo was 'teh', so I opened 47 tabs to interview every 'the' in the document about its alibi."

# Guard the entry's key constraint: the line must stay exactly 97 chars
# (inside the 1-200 gate); a later edit that changes its length must fail loudly.
assert len(LINE) == 97, "line must be exactly 97 chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
