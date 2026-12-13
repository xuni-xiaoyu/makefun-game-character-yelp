"""Your Game Character's One-Line Yelp Review of How You Play.

The character reviews the player the way a betrayed companion
would: great at looting, hopeless at loyalty, and already
wondering whether the respawn drops anything better.
"""

from pathlib import Path

STARS = "★★☆☆☆"
VERDICT = "Great loot goblin, terrible hero:"
EVIDENCE = "looted my corpse, skipped my funeral, then asked if I respawn with better drops."
LIMIT = 199


def compose() -> str:
    """Assemble stars, verdict, and evidence into one review."""
    return f"{STARS} — {VERDICT} {EVIDENCE}"


def checked(line: str) -> str:
    """Enforce the gate: one line, non-empty, within the cap."""
    if "\n" in line or "★" not in line:
        raise ValueError("the review needs stars on one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"review is {len(line)} chars, limit {LIMIT}")
    return line


def main() -> None:
    line = checked(compose())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"{line} [{len(line)}/{LIMIT}]")


if __name__ == "__main__":
    main()
