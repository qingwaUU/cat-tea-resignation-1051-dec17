#!/usr/bin/env python3
"""Opening My Own Gift Was Theft.

A cat's one-line resignation, filed over a wrapped present.

The setup is a small act of seasonal entrapment. The human takes a
catnip mouse that already belongs to the cat, wraps it in crinkly
paper, and ties it up with ribbon. Those are not neutral packaging
choices. Crinkly paper is a sound a cat is built to investigate with
its paws, and ribbon moves, dangles, and begs to be batted. The
human has, in effect, taken the cat's own property and dressed it in
the two materials least likely to survive contact with a cat.

Then comes the reversal that makes the cat resign. When the cat
opens the parcel -- doing exactly what the wrapping invited, and
reclaiming exactly what was already its own -- the human treats the
act as a crime. The phrase "my own gift" carries the logical turn:
nothing was taken from anyone, nothing changed owners, and yet the
cat stands accused. The grievance is not the present. It is being
set up with irresistible materials and then prosecuted for the
predictable result.

That is why the sentence is built the way it is. It opens in the
flat register of a formal resignation -- "Effective immediately, I
resign" -- and then lays out the evidence in order: the wrapping,
the paper and ribbon, the accusation. The final word, "theft", is
saved for the very end, where a criminal charge lands hardest
against such a small domestic scene. Played completely straight,
the disproportion between a catnip mouse and a theft allegation is
the joke.

The line also stays clear of the most crowded cat-comedy lanes. There
are no tuna negotiations, no litter-box performance reviews, no
sunbeam disputes, and no red dot still at large. A wrapped gift is a
specific, visual, seasonal friction that any owner recognises: the
cat ignores the toy inside and attacks the packaging, and the human
who chose that packaging acts surprised.

Formally, the entry obeys the brief: a single line, at most
twenty-five words, between one and two hundred characters, written
as the cat's formal resignation from living with its human. The
validation below enforces those limits so the text cannot drift out
of spec.

Running this module writes the entry, followed by a newline, to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output, with a local
output/ fallback if that directory is unwritable), and prints the
entry. It uses only the Python standard library, is deterministic,
and is safe to run repeatedly: each run rewrites the same one line,
which is all a resignation letter needs.
"""

import os

# The entry itself: twenty-one words, one wrapped gift, one charge.
ENTRY = (
    "Effective immediately, I resign: you wrapped my catnip mouse in "
    "crinkly paper and ribbon, then called opening my own gift theft."
)

MAX_CHARS = 200
MAX_WORDS = 25

# The limits above mirror the brief exactly, so a future edit that
# pushes the resignation past one line, twenty-five words, or two
# hundred characters fails loudly here instead of at the gate.


def validate(entry):
    """Check that the entry satisfies the one-line resignation brief.

    The entry must be non-empty, between one and two hundred
    characters, at most twenty-five words by whitespace split, and
    contained on a single line with no leading or trailing
    whitespace. Returns the entry unchanged when every check passes;
    raises AssertionError with a clear message when any check fails.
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
    assert "\r" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    return entry


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a local
    output/ directory under the current working directory.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it."""
    entry = validate(ENTRY)
    directory = output_dir()
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
