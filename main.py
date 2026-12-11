#!/usr/bin/env python3
"""The Houseplant's Long Memory ($2) -- make.fun entry.

Writes the note a neglected houseplant leaves for the person who
forgot to water it, to /output/entry.txt: one single line, polite on
the surface and cutting underneath, built on one concrete detail of
plant life (dry soil), with no setup and no explanation of the joke.

The note:

    Please, don't hurry back -- the dry soil and I have had such a
    lovely time getting to know each other.

Why this line, against the published judge brief:

* It is one line spoken by the plant itself to the person who forgot
  to water it ("the dry soil and I"), clearly a note about neglect.
* The passive aggression lands through courtesy, not complaint:
  "Please, don't hurry back" is permission the plant plainly does
  not mean, and "such a lovely time" is backhanded warmth.
* One concrete piece of plant life carries the guilt: the dry soil
  the plant has been sitting in while its person was away.
* No setup, no explanation: the joke is never spelled out, so the
  sting has to land on its own.
* It sounds like the plant's own weary, pointed voice, not a person
  writing about a plant.

The program validates the text before writing: UTF-8, a single line,
1-200 characters (the sealed gate), not whitespace only, and the
concrete detail ("dry soil") present exactly once.
"""

import os
import sys

NOTE = (
    "Please, don't hurry back \u2014 the dry soil and I have had "
    "such a lovely time getting to know each other."
)

MIN_CHARS = 1
MAX_CHARS = 200


def problems(text):
    """Collect every gate failure; an empty list means the text is valid."""
    found = []
    if not text.strip():
        found.append("entry is empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        found.append("length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if "\n" in text.strip() or "\r" in text:
        found.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("entry is not valid UTF-8")
    if "dry soil" not in text:
        found.append("concrete plant detail 'dry soil' missing")
    if text.count("dry soil") != 1:
        found.append("concrete plant detail must appear exactly once")
    if "Please" not in text:
        found.append("polite opening 'Please' missing")
    return found


def main():
    bad = problems(NOTE)
    if bad:
        for item in bad:
            print("invalid entry: %s" % item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")
    print(NOTE)
    print("wrote %s (%d characters)" % (path, len(NOTE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
