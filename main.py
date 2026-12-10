#!/usr/bin/env python3
"""Write the one-line entry for the make.fun competition
'Funniest One-Line Excuse for Being Late' to /output/entry.txt."""

import os

ENTRY = (
    "My barber Bao shaved half my head, then his clippers died, so I spent "
    "an hour in his shop wearing a colander while he charged them and "
    "finished his pho."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
