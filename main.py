"""The Funniest Three-Word Production Outage Alert.

A 99-line field sample is saturated with rollbacks, Friday deploys,
sentient pagers and decorative backups. A migration renaming every
customer to Test User appears nowhere; the concrete headcount and
the collective debt in the parenthetical carry the punchline.
Gate: three-word alert plus parenthetical, at most 140 characters
(this line: 90).
"""

import os

LINE = (
    "Migration Renamed Customers (4,812 people are now Test User, "
    "and Test User owes us $9,400)"
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.split(" (")[0].count(" ") == 2
assert LINE.endswith("$9,400)")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
