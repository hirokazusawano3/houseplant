"""Houseplant's one-line complaint after a week without water.

Writes the plant's text message to /output/entry.txt and prints it.
The line is built as an escalating confession: seven days counted,
an exact number of leaves dropped somewhere personal, a shameful
fallback water source, and a final sulky message relayed through
the cactus, which keeps the plant's dignity technically intact.
"""

import os

TEXT = (
    "Day 7 without water: I have dropped exactly 11 leaves on "
    "your pillow, started drinking the dog bowl, and told the "
    "cactus to tell you I said nothing."
)


def _self_check():
    # Construction notes: the grievance list must escalate in order --
    # leaves on the pillow (petty), the dog bowl (desperate), then the
    # cactus relay (pure wounded pride). Reordering them flattens the
    # laugh, so pin the order here as well as the 160-character gate.
    assert 1 <= len(TEXT) <= 160
    assert TEXT.index("pillow") < TEXT.index("dog bowl") < TEXT.index("cactus")


def main():
    _self_check()
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
