"""Self-check mirroring the competition gate and brief.

Gate (kit): /output/entry.txt is UTF-8 text of 1-1000 characters, not
only whitespace. Brief target: 600-950 characters across several lines,
covering ingredients, exact ratios, step-by-step method and one pro tip.
"""

MIN_CHARS = 600
MAX_CHARS = 950
HARD_CAP = 1000


def check(card: str) -> int:
    """Validate the card and return its character count."""
    count = len(card)
    assert card.strip(), "card is only whitespace"
    assert card == card.strip(), "leading/trailing whitespace"
    assert not card.endswith("\n"), "trailing newline"
    assert count <= HARD_CAP, f"over hard cap: {count} > {HARD_CAP}"
    assert MIN_CHARS <= count <= MAX_CHARS, (
        f"outside brief range: {count} not in {MIN_CHARS}-{MAX_CHARS}"
    )
    assert card.count("\n") >= 5, "card must span several lines"
    for marker in ("Sauce (6:3:2:1)", "1. ", "2. ", "3. ", "4. ", "PRO TIP:"):
        assert marker in card, f"missing required section: {marker}"
    card.encode("utf-8")  # must be valid UTF-8 text
    return count
