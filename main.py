#!/usr/bin/env python3
"""Three Years, Zero Messages.

The one reply that ends any group-chat argument.

Every group chat has the same cast. Two people are arguing, at
length, in front of everyone. And somewhere in the member list is
the person who has not typed a word in years: added long ago, never
left, never spoke, quietly reading everything. The arguers have
forgotten that person exists. They are performing as if the chat
were a private duel, when it is actually a stage with a silent
audience.

This reply is that person, speaking for the first time. Its power
is not an argument, a verdict, or a rule. It is the shock of the
rare speaker. When someone who has said nothing for three years
finally types, everyone stops to read it, because the rarity itself
says: this had to be worth breaking silence for.

The line is built in three beats. First, deadpan statistics:
"Three years in this chat, zero messages." The absurd precision is
the setup, and it is instantly recognisable to anyone who has ever
scrolled a member list and wondered who half those people are.
Second, the anticlimax that raises the stakes: "Breaking my silence
for this:" -- of everything said in three years, this argument is
what finally forced a message. Third, the sting, saved for the
final position: "you're both embarrassing yourselves."

That last phrase is chosen carefully. It does not declare either
side wrong about whatever the argument was supposedly about, so
neither side can appeal it without re-opening the fight. It judges
the performance, not the position. And it is self-enforcing: the
next message either stops, or it proves the charge in front of the
same silent audience. There is no reply that wins.

This deliberately avoids the crowded lanes of group-chat humour:
no mock-official ruling, no court adjourned, no whoever-types-next
hosts dinner, no voice-note rule, no screenshot threat, no grandma
is watching. Those replies comment on the argument or propose a
procedure. This one changes who is speaking, and that is why it
can end the argument cold instead of becoming part of it.

Formally, the entry obeys the brief: a single message, at most
twenty-five words, at most two hundred and eighty characters. The
validation below enforces those limits so the text cannot drift
out of spec.

Running this module writes the entry, followed by a newline, to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output, with a local
output/ fallback if that directory is unwritable), and prints the
entry. It uses only the Python standard library, is deterministic,
and is safe to run repeatedly: each run rewrites the same one
message, which is all a lurker ever sends.
"""

import os

# The entry itself: sixteen words, three beats, one sting.
ENTRY = (
    "Three years in this chat, zero messages. Breaking my silence "
    "for this: you're both embarrassing yourselves."
)

MAX_CHARS = 280
MAX_WORDS = 25


def validate(entry):
    """Check that the entry satisfies the one-message brief.

    The entry must be non-empty, at most two hundred and eighty
    characters, at most twenty-five words by whitespace split, and
    contained on a single line with no surrounding whitespace.
    Returns the entry unchanged when every check passes; raises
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


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a local
    output/ directory under the current working directory.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it.

    Validation runs before any file is touched, so a bad entry can
    never leave a stale or partial output file behind.
    """
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
