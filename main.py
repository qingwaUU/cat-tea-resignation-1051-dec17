#!/usr/bin/env python3
"""The 3 A.M. Tea Emergency -- a cat's one-line resignation.

The grievance is a false alarm, and that is exactly what makes it sting.
At three in the morning the cat heard the unmistakable sound of a can
opener and sprinted -- full commitment, no hesitation, paws skidding on
the kitchen floor -- only to discover that the supposed emergency was
not food at all. It was just the human making tea.

That single moment carries the whole joke. The tone is formal
resignation: measured, official, effective immediately, as if a senior
employee were handing in a letter after years of loyal service. The
offence, by contrast, is a tiny domestic betrayal. Nobody was starved,
nobody was locked out, nobody lost a sunbeam. The cat was merely
summoned by a sound that promised one thing and delivered another, and
the humiliation of arriving at speed for nothing is, from the cat's
point of view, more than enough reason to quit.

The line deliberately avoids the saturated territory of cat humour:
no sunbeam disputes, no tuna-as-rent negotiations, no complaints about
doors being closed or opened on the wrong side. Instead it picks one
specific, visual, repeatable household sound -- the can opener -- and
one specific anticlimax -- tea. Anyone who has lived with a cat knows
that sound travels through walls, that the sprint is real, and that
the stare afterwards is withering. The resignation writes itself.

Formally, the entry obeys the brief for this bounty: it is a single
line, it is written as the cat's formal resignation, it stays within
twenty-five words, and it stays within two hundred characters. The
validation below enforces those limits so the submitted text can never
silently drift out of spec if it is edited later.

Running this module writes the entry, followed by a newline, to
/output/entry.txt and prints the entry to standard output. It uses
only the Python standard library, creates the output directory if it
does not already exist, and is safe to run repeatedly: each run simply
rewrites the same one line, which is all a resignation letter needs.
"""

import os

# The entry itself: one formal line, fifteen words, no wasted motion --
# much like the sprint that the tea failed to reward.
ENTRY = "Effective immediately, I resign: the 3 a.m. 'emergency' can opener was only you making tea."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 200
MAX_WORDS = 25


def validate(entry):
    """Check that the entry satisfies the one-line resignation brief.

    The entry must be non-empty, at most two hundred characters long,
    at most twenty-five words long, and contained on a single line.
    Returns the entry unchanged when every check passes, and raises
    AssertionError with a clear message when any check fails.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be between 1 and {MAX_CHARS} characters, "
        f"got {len(entry)}"
    )
    words = entry.split()
    assert 1 <= len(words) <= MAX_WORDS, (
        f"entry must be between 1 and {MAX_WORDS} words, "
        f"got {len(words)}"
    )
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    return entry


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
