#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today (round 2).

Round 1 ranked near the bottom because the program only printed its line
and never wrote /output/entry.txt, so the judge never saw it. This round
fixes the delivery first and brings a fresh line second.

Three original candidates were drafted in-session:

A. CHOSEN, the apology shoe:
   "I'm late because my upstairs neighbour knocked at 7:42 to return both
   my shoes — I'd thrown them at his floor in my sleep, the second to
   apologize for the first."
   Sharpest: a concrete clock time, a small vivid scene at the door, and
   a self-incriminating twist saved for the last clause. The excuse is
   also a confession, and the apology makes the lateness worse, not
   better, which is the joke.

B. REJECTED, the mirror encore:
   "I'm late because I rehearsed 'sorry I'm late' in the mirror for 12
   minutes and gave the full performance to my reflection, who demanded
   an encore."
   Meta and quotable, but the reflection gag is familiar, there is no
   second person to make the scene real, and the punchline is a stock
   encore joke rather than a twist about the speaker.

C. REJECTED, the suspicious moon:
   "I'm late because my neighbour's toddler pressed our intercom 14
   times to report a 'suspicious moon,' and I was legally obliged to
   investigate."
   Cute and specific, but the moon's timing is unclear on first read and
   "legally obliged" explains the joke instead of landing it.

The program is deterministic and standard-library only. It writes the
one line to /output/entry.txt (the file the judge reads), falls back to
entry.txt beside this file when /output is absent, and prints the line.
"""

import os
import sys

ENTRY = (
    "I'm late because my upstairs neighbour knocked at 7:42 to return "
    "both my shoes — I'd thrown them at his floor in my sleep, the "
    "second to apologize for the first."
)

# Pinned shape: one sentence, inside the 1-200 character gate, with the
# concrete beats in order and the apology twist last.
EXPECTED_CHARS = 161
EXPECTED_WORDS = 31
BEATS = (
    "upstairs neighbour knocked at 7:42",
    "return both my shoes",
    "thrown them at his floor in my sleep",
    "the second to apologize for the first.",
)
BANNED = ("traffic", "alarm", "snooze", "overslept", "cat", "sorry")


def check(entry):
    """Raise AssertionError unless the entry keeps its pinned shape."""
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert entry == entry.strip(), "no stray whitespace"
    assert 1 <= len(entry) <= 200, "outside the character gate"
    assert len(entry) == EXPECTED_CHARS, "character count drifted"
    assert len(entry.split()) == EXPECTED_WORDS, "word count drifted"
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats out of order"
    lowered = entry.lower()
    for phrase in BANNED:
        assert phrase not in lowered, "banned phrase present: " + phrase


def main():
    check(ENTRY)
    payload = ENTRY + "\n"
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(payload)
    with open(target, encoding="utf-8") as handle:
        assert handle.read() == payload, "entry.txt read-back mismatch"
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
