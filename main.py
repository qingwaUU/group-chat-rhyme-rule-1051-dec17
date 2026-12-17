"""Summarize Both Sides, In Rhyme.

The one reply that ends any group chat argument.

Mechanism: this is a procedural trap, not a verdict. Most group-chat
endings fail because they pick a winner, and the loser immediately
reopens the fight to defend themselves. This reply refuses to judge
either side. Instead it changes the rules for whoever speaks next:
the price of continuing the argument is first summarizing both
sides fairly, in rhyme, before disagreeing with anyone.

That price is deliberately awkward in three compounding ways.
First, fairness is expensive: you cannot strawman the other side,
because everyone in the chat just watched the argument and will
spot a rigged summary instantly. Second, rhyme is expensive: even
a fair summary has to be forced into verse, which takes real
effort and a little public embarrassment. Third, the burden falls
on whoever types next, so nobody wants to be next. Each person
hopes someone else will pay the cost, and while everyone waits,
the argument quietly loses its momentum and dies of neglect.

The trap is also self-enforcing. If someone does pay the price and
produces a fair rhyming summary, the chat usually laughs, cools
down, and moves on -- the summary itself proves both sides were
heard. If nobody pays, silence wins. Either way the fight ends
without anyone being declared the loser, which is exactly why it
can end at all.

This deliberately avoids the saturated templates in this category:
no court-adjourned gavel jokes, no snacks or popcorn distractions,
and no screenshot threats. Those replies comment on the argument
from outside; this one rewires the cost of continuing it from
inside, using only a rule everyone can see is fair.

The program itself is intentionally tiny and dependency-free. It
validates the entry against the contest limits, writes it to
/output/entry.txt, and prints it to stdout.
"""

import os

ENTRY = (
    "New rule: whoever types next has to summarize both sides "
    "fairly, in rhyme, before disagreeing."
)

MAX_CHARS = 280
MAX_WORDS = 25
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(entry: str) -> None:
    """Assert the entry satisfies the contest length limits.

    The entry must be non-empty, at most 280 characters, and at
    most 25 words. Raising here is better than silently submitting
    an over-long reply that would be rejected or truncated.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be 1..{MAX_CHARS} characters, got {len(entry)}"
    )
    word_count = len(entry.split())
    assert word_count <= MAX_WORDS, (
        f"entry must be at most {MAX_WORDS} words, got {word_count}"
    )
    assert "\n" not in entry.strip(), "entry must be a single line"


def main() -> None:
    """Validate the entry, write it to /output/entry.txt, print it.

    Validation runs before any file is touched, so a bad entry can
    never leave a stale or partial output file behind.
    """
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
