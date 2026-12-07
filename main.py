#!/usr/bin/env python3
"""Write one GPS joke to /output/entry.txt.

The joke is a single line spoken by a GPS unit to a driver who is
completely lost: calm navigation voice, cheerful confidence, absurd
destination. No "recalculating" gag -- the judges have heard it.
"""

import os

JOKE = (
    "In 500 feet, turn left into the cornfield. "
    "Your destination is in there somewhere, "
    "and I have never sounded more sure of anything in my life."
)


def main() -> None:
    # Gate check, same rules as the scorer: UTF-8, 1-200 chars, not blank.
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
