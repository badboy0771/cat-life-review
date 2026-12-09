"""Your Cat's One-Line Review of Your Life Choices.

Kopi is a three-legged tuxedo cat who holds a nightly audit of his
human's life at 3 a.m. sharp. His findings, in one line:

  * Overtime exists only to fund salmon.
  * The salmon gets exactly one sniff, then is abandoned.
  * No date has ever survived the 3 a.m. yowling review, so the
    human stays single -- which Kopi counts as a win, because it
    means more lap, more blanket, and zero competition.

The program is deterministic: it writes the same single line on
every run, with no trailing newline, to /output/entry.txt. The
line is 1-199 characters, per the competition gate.
"""

import os

# The audit, assembled from its three findings so each clause stays
# readable in the source while the output stays a single line.
_OPENING = "Kopi, my three-legged tuxedo, has audited my life: "
_SALMON = "I work late to buy salmon he sniffs once, "
_DATING = "then stay single because no date survives his 3 a.m. yowling review."

LINE = _OPENING + _SALMON + _DATING

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Return the final entry line, validated against the gate."""
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-199 characters")
    return line


def main():
    line = build_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
