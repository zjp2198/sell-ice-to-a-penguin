#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line entry for make.fun.

Writes one line, 156 characters, that sells ice to a penguin, to
/output/entry.txt, where the judge reads it. Pure stdlib, deterministic,
no randomness, no network, no clock, no input data. The same line is
written on every run.

The pitch: it opens by answering the only objection that matters — the
ice under a penguin's feet is free — then turns on an absurd, specific
image: 10,000-year-old glacier ice, hand-chipped by a polar bear who
takes his work very seriously. The kicker lands on the last words:
he only made one. Scarcity is the reason to buy, delivered as the
punchline. No snow, cold or fish jokes.
"""

import os
from pathlib import Path

# The pitch, in one line. Frozen text: the sealed gate scores this exact
# string (1-199 characters), so revise the code around it, never the words.
LINE = "This isn't the ice under your feet — it's 10,000-year-old glacier ice, hand-chipped by a polar bear who takes his work very seriously, and he only made one."

# The sealed gate accepts 1 to 199 characters, not only white space;
# fail loudly here instead of writing a file the judge would list invalid.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
assert "\n" not in LINE and LINE.strip(), "line must be a single line"


def validate_line() -> None:
    """Fail loudly before writing, instead of handing the judge a file
    the sealed gate would list invalid, or a pitch missing the pieces
    the brief requires."""
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert LINE.strip(), "line must not be only white space"
    LINE.encode("utf-8")  # raises if the text is not UTF-8
    for required in (
        "ice",              # the product being sold
        "polar bear",       # the absurd craftsman: the laugh
        "only made one",    # scarcity: the reason to buy, as the punchline
    ):
        # Note: the word "penguin" is deliberately not in the line — the
        # pitch addresses the buyer in second person ("your feet") and the
        # competition brief supplies that the buyer is a penguin. Forcing
        # the word in would waste characters and flatten the turn.
        assert required in LINE, f"line is missing {required!r}"


def main() -> None:
    validate_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-199).
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
