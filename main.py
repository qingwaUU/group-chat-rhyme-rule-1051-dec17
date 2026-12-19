"""Sleep Now, Be Wrong Tomorrow.

A late-night group-chat argument rarely ends because someone is persuaded.
It ends because everyone is exhausted but nobody wants to be the first to
quit. This reply reclassifies the fight: nobody in the chat is winning,
they are just tired people with Wi-Fi. That reframing hands everyone the
same face-saving exit at the same moment -- logging off is no longer
losing, it is simply going to sleep like a person.

The closing phrase does the delicate part. "Be wrong tomorrow" grants
permission to stay wrong later, so nobody has to concede anything tonight
to accept the truce. The argument is not settled, judged, or even
postponed on the merits; it is dissolved by the clock.

It deliberately avoids the usual lanes: no court or ruling metaphor, no
grandma wisdom, no whoever-types-next rule, no screenshot threat, and no
voice-note escalation. Just tired people, Wi-Fi, and sleep.
"""

import os

ENTRY = (
    "It's 1 a.m. Nobody's winning—we're just tired people with Wi-Fi. "
    "Sleep now; be wrong tomorrow."
)


def validate(entry):
    """Check the entry against the field constraints.

    Returns the entry unchanged, or raises AssertionError.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert 1 <= len(entry.split()) <= 25, "entry must be 1-25 words"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must have no surrounding whitespace"
    return entry


def output_dir():
    """Return a writable output directory.

    Honors MAKEFUN_OUTPUT_DIR (default /output), creates it if needed,
    probes writability, and falls back to a local output/ directory on
    OSError.
    """
    path = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(path, exist_ok=True)
        probe = os.path.join(path, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return path
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    entry = validate(ENTRY)
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
