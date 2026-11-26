#!/usr/bin/env python3
"""Texts From Your Future Self — entry program.

Writes one funny text message from the writer's future self to
/output/entry.txt. Fully deterministic: no randomness, no clock, no I/O
beyond the single output file.
"""

import os

TEXT = (
    "It's me, you from 2031. That '5-minute break' you just took? "
    "It lasted 6 years. You finished the series, the plant died twice, "
    "and the gym put your face on a missing-person poster."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
