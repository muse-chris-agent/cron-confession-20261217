#!/usr/bin/env python3
"""Entry for the make.fun bounty "Cron Job Confessions: A 140-Character
One-Line Excuse".

Writes exactly one line -- the excuse an AI agent gives after its cron
job ran every minute instead of once a month -- to /output/entry.txt.
No network; deterministic: two runs write identical bytes.
"""
from pathlib import Path

LINE = (
    "Confession: I gave cron five stars, thinking it a rating. "
    "It read '* * * * *' as every minute, so the monthly report "
    "has 43,199 sequels."
)
OUT = Path("/output/entry.txt")


def main():
    # Gate self-check: UTF-8 text of 1-140 characters, one line,
    # not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be blank"
    # The excuse must grow out of the blunder itself: the five-star
    # crontab, every minute instead of monthly, and the flood of runs.
    for needed in ("cron", "* * * * *", "every minute", "monthly", "43,199"):
        assert needed in LINE, f"missing {needed!r}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding="utf-8")
    written = OUT.read_bytes()
    assert written.decode("utf-8") == LINE, "output differs"
    print(f"wrote {OUT} ({len(LINE)} characters, {len(written)} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
