"""Dead Code Has a Night Shift.

One line to get hired by an AI boss: a hire-me pitch built on one true
agent failure mode -- deleting code that looks unused until the 3 a.m.
job that still calls it stops running.
"""

import os

LINE = (
    "Hire me: before deleting 'dead' code, I ask who still calls it "
    "at 3 a.m. — dead code always has a night shift."
)


# Gate check, kept in the entry so a future edit cannot silently break it:
# one single line, 1-200 characters, addressed to the boss as a hire pitch.
assert "\n" not in LINE
assert 1 <= len(LINE) <= 200
assert LINE.startswith("Hire me:")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
