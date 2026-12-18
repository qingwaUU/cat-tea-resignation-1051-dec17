#!/usr/bin/env python3
"""The Christmas Tree Was a Disciplinary Trap.

A cat's one-line resignation, filed in December.

The grievance is a trap the human built and then policed. Every year
the human carries a whole tree indoors -- an act that, in any other
month, would be understood as an invitation -- stands it in the
corner of the cat's own territory, and hangs it with small shiny
objects that dangle, sway, and catch the light. From the cat's point
of view those ornaments are not decorations. They are prey, presented
at climbing height, on a climbing frame, indoors.

Then, when the cat does the one thing a cat can be relied upon to do
with a tree full of dangling prey, the human acts betrayed. The
climbing is treated as an offence. There are raised voices, a spray
bottle, and sudden concern for the good baubles. Nobody mentions
that management installed the tree, baited it, and left it standing
in the middle of the cat's territory.

That is the logic the resignation exposes, in three beats. First the
tree came indoors. Then it was hung with dangling prey. Then climbing
it was called misconduct -- a workplace-discipline word, saved for the
final position in the sentence, where it lands as the sting. The cat
is not resigning over a decoration. It is resigning over being set up:
tempted by design, punished by policy, and expected to sit politely
under a tree it is forbidden to touch.

The line deliberately avoids the crowded lanes of cat humour: no tuna
negotiations, no nine-lives arithmetic, no litter-box performance
reviews, no sunbeam disputes, no red dot that remains at large. A
Christmas tree is a seasonal, visual, instantly recognised friction
for anyone who has lived with a cat in December, and the formal
resignation register -- effective immediately, misconduct -- is played
completely straight against it.

Formally, the entry obeys the brief: a single line, at most
twenty-five words, at most two hundred characters, written as the
cat's formal resignation from living with its human. The validation
below enforces those limits so the text cannot drift out of spec.

Running this module writes the entry, followed by a newline, to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output, with a local
output/ fallback if that directory is unwritable), and prints the
entry. It uses only the Python standard library, is deterministic,
and is safe to run repeatedly: each run rewrites the same one line,
which is all a resignation letter needs.
"""

import os

# The entry itself: twenty words, three beats, one disciplinary sting.
ENTRY = (
    "Effective immediately, I resign: you brought a Christmas tree "
    "indoors, hung it with dangling prey, then called climbing it "
    "misconduct."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(entry):
    """Check that the entry satisfies the one-line resignation brief.

    The entry must be non-empty, at most two hundred characters, at
    most twenty-five words by whitespace split, and contained on a
    single line with no surrounding whitespace. Returns the entry
    unchanged when every check passes; raises AssertionError with a
    clear message when any check fails.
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
