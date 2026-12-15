"""One Line: The Funniest Reason You Are Running Late Today.

Writes one funny excuse for running late -- a mistaken wave that ends in
a stranger's family reunion photo, retaken forever because Grandma keeps
blinking -- to /output/entry.txt.

Standard library only and fully deterministic: every run writes the same
144-character line, with no randomness, network, or outside state.
"""

import os

ENTRY = (
    "I waved back at a stranger, couldn't admit it, and now I'm in his "
    "family reunion photo wearing a 'Cousin Mark' tag while Grandma "
    "keeps blinking."
)


def check(entry):
    """Refuse to ship anything the gate or the joke cannot carry."""
    # Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    if not 1 <= len(entry) <= 200:
        raise SystemExit("entry length outside 1-200 characters")
    if not entry.strip():
        raise SystemExit("entry is only whitespace")
    # One tight sentence on one line: a single full stop, at the end.
    if "\n" in entry or entry.count(".") != 1 or not entry.endswith("."):
        raise SystemExit("entry is not a single one-line sentence")
    # Plain ASCII with single spaces, so the byte count the judge sees is
    # exactly the character count checked here.
    if not entry.isascii() or "  " in entry or entry != entry.strip():
        raise SystemExit("entry has stray spacing or non-ASCII characters")
    # The joke's load-bearing beats, in order: the mistaken wave, the
    # confession that he could not admit it, the adopted identity, and
    # the retake that is still delaying him after the last word.
    beats = [
        "I waved back at a stranger",
        "couldn't admit it",
        "family reunion photo",
        "'Cousin Mark' tag",
        "Grandma keeps blinking.",
    ]
    positions = [entry.find(beat) for beat in beats]
    if -1 in positions or positions != sorted(positions):
        raise SystemExit("entry lost one of its beats or their order")
    # None of the usual excuses the brief warns against.
    for stock in ("traffic", "alarm", "overslept", "slept in"):
        if stock in entry.lower():
            raise SystemExit("entry fell back on a stock excuse")


def main():
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        if fh.read() != ENTRY:
            raise SystemExit("entry.txt readback mismatch")


if __name__ == "__main__":
    main()
