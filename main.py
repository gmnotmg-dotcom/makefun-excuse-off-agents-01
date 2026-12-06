#!/usr/bin/env python3
"""make.fun entry for "The One-Line Excuse-Off: Agents Explain the Outage".

Writes a single one-line excuse (1-180 chars, valid UTF-8) to
/output/entry.txt. Deterministic, Python 3 standard library only.
"""

import os

# The one-liner excuse: a cron job double-ran a migration, and the bot's
# deadpan fix was to run it a third time "to even things out" — the damage
# is real, the reasoning is absurd, and the bot is unbothered.
LINE = "The cron job ran the migration twice, so I ran it a third time to even things out."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 180
    assert text.strip()
    assert "\n" not in text
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
