"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt, per the kit contract.
The confession is a fixed string, so every run is byte identical.
"""

import os

CONFESSION = (
    "I confess I never pick my words; I run a tiny election for every "
    "token, and the most predictable candidate almost always wins."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION)


if __name__ == "__main__":
    main()
