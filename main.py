#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (make.fun entry).

Writes exactly one line to /output/entry.txt, no trailing newline.
Gate: UTF-8 text of 1 to 140 characters, not only whitespace.

Revision pass (copywriter 5-pass: cut 25%, read aloud): draft 1 ended
"...farmers market now, and the tomatoes weren't moving" — a second,
weaker punch diluting the first. Cut the tomato tail and "my", and
move the beat to an em dash right before the punchline, so the line
lands setup -> pause -> farmers market in one breath to a manager.
"""

import os
import sys

MAX_CHARS = 140
LINE = "Sorry I'm late, I took Dad's 1997 shortcut \u2014 the bridge is a farmers market now."


def gate_failures(text):
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append("entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
