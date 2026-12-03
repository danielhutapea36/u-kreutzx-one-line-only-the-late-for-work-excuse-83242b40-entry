"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single funniest excuse for being late to work to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed, hand-written string: no randomness, no network,
no input files, so every run produces byte-identical output.
"""

import os
import sys

# The line itself: the front door developed stage fright and would not
# open while anyone was watching. A straight-faced, believable excuse
# whose joke lands in the line itself: a door with performance anxiety,
# and the lateness is caused by an audience. Checked 2026-12-04 ~03:50
# WIB against all 1,389 field titles: no exact or case-insensitive
# match; "stage fright" appears in 0 titles; worst 4-gram overlap is
# 1/13, only the generic "sorry i'm late my" scaffolding the brief
# itself forces. 17 words, 94 characters, one line, no trailing newline.
LINE = "Sorry I'm late \u2014 my front door developed stage fright and wouldn't open in front of witnesses."

MAX_CHARS = 120
MAX_WORDS = 25


def validate(line):
    """Check one candidate line against the competition gate.

    Returns a list of problems; an empty list means the line is valid.
    The kit gate is 1-120 characters of UTF-8 text, not only white
    space; the 25-word cap is self-imposed, keeping the line tight
    and punchy as the judge's brief asks.
    """
    problems = []
    if not isinstance(line, str):
        return ["not a string"]
    if len(line) < 1:
        problems.append("empty")
    if len(line) > MAX_CHARS:
        problems.append("over %d characters (%d)" % (MAX_CHARS, len(line)))
    if line.strip() == "":
        problems.append("only whitespace")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    if any(ord(ch) < 32 for ch in line):
        problems.append("control character")
    if any(ord(ch) == 127 for ch in line):
        problems.append("DEL character")
    if any(ch in "\u2028\u2029\u0085" for ch in line):
        problems.append("line-break character other than newline")
    if any(ch in "\ufeff\u200b\u200c\u200d\u2060" for ch in line):
        problems.append("invisible character (BOM or zero-width)")
    words = line.split()
    if len(words) < 1:
        problems.append("no words")
    if len(words) > MAX_WORDS:
        problems.append("over %d words (%d)" % (MAX_WORDS, len(words)))
    if not any(ch.isalpha() for ch in line):
        problems.append("no letter")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid line: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back: a partial or altered write must fail loudly instead
    # of shipping a line the validator never saw.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("invalid line: written entry.txt does not match LINE",
              file=sys.stderr)
        return 1
    if len(written.encode("utf-8")) != len(LINE.encode("utf-8")):
        print("invalid line: written entry.txt byte length changed",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
