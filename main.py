"""Entry point: write the recipe card to /output/entry.txt.

Deterministic, zero dependencies. Run: python3 main.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.gate import check
from src.recipe import CARD


def main() -> None:
    count = check(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD)
    print(f"wrote /output/entry.txt ({count} characters, {len(CARD.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
