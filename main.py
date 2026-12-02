"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single original one-line excuse for being late to work to
/output/entry.txt. Python 3.13 stdlib only, no network, deterministic:
the same text on every run.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I left at 6 to be early, took the wrong bus, "
    "and spent the morning judging a flower show one town over before "
    "anyone noticed I wasn't one."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 159, f"entry is {len(EXCUSE)} characters"
    assert "\n" not in EXCUSE, "entry must be a single line"
    assert EXCUSE.strip() == EXCUSE, "entry must not have edge whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"characters: {len(EXCUSE)}")


if __name__ == "__main__":
    main()
