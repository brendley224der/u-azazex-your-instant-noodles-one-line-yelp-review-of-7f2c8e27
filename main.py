"""Your Instant Noodles' One-Line Yelp Review — make.fun entry.

Pure Python standard library. Writes one Yelp-style review, spoken by a
single pack of instant noodles, to /output/entry.txt. Deterministic:
the same line on every run, no randomness, no network, no input files.

The line (171 characters, gate is 1-199) was picked from the candidates
in DRAFTS.md: the packet's own grievance ("I was promised three
minutes"), a visual star rating, three details from that one night
(2:07 a.m., third packet this week, yesterday's mug, essay due at
nine), and one payoff — the noodles promoted to "the study plan".
"""

import os

LINE = (
    "★★☆☆☆ I was promised three minutes; it's 2:07 a.m., I'm his "
    "third packet this week, eaten from yesterday's mug over an essay "
    "due at nine—and apparently I'm the study plan."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-199 characters of UTF-8 text, not only whitespace —
    if a future edit breaks the gate, fail loudly instead of silently
    entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 199, "must fit the 1-199 character gate"
    assert line.strip(), "must not be only whitespace"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
