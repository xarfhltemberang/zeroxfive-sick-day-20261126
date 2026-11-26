#!/usr/bin/env python3
"""Write the funniest sick-day excuse (one line) to /output/entry.txt.

Bounty: u-zeroxfive-the-funniest-sick-day-excuse-37423a36
Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only whitespace, and a single line.

The excuse: a sneeze so violent it throws your back out is the kind of
thing a boss might half believe and a coworker would laugh at, it is not
one of the worn fever/dog/dead-grandmother excuses, and the funniest
image -- calling in from the floor of the bathroom -- lands at the end.
It reads like a real text message, not a joke built for a contest.
Every word earns its place: no "sorry, can't come in" throat-clearing,
no "currently" -- the setup is the sneeze, the punchline is the floor.
"""

import os

ENTRY = (
    "I sneezed so hard this morning I threw my back out, so I'm calling "
    "in sick from the floor of my bathroom."
)


def main() -> None:
    # Gate assertions, matching the kit exactly.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline


if __name__ == "__main__":
    main()
