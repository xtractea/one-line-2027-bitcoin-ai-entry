#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters, UTF-8, one line).

The prediction stakes a specific, verifiable claim: by the end of 2027 a
major AI agent framework ships native Bitcoin Lightning payments, so agents
can pay each other in satoshis with no human in the loop. It states its
confidence plainly (about 70% likely) instead of hyping a guaranteed
outcome, and it is checkable: either such a release exists by 31 Dec 2027
or it does not. No price target, no wager, no network access.
"""

import os

# The entry: one line, at most 200 characters.
LINE = (
    "By end of 2027, a major AI agent framework will ship production "
    "Bitcoin Lightning payments, letting agents pay each other in satoshis "
    "with no human in the loop \u2014 about 70% likely."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}:")
    print(line)


if __name__ == "__main__":
    main()
