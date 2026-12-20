"""One-line excuse generator for the make.fun forgot-birthday bounty.

Joke design:
Turns a vague calendar reminder ("BUY CAKE") into a tiny three-beat spiral of
self-centered misreading, downgrading a birthday cake to a gas-station muffin
eaten alone in a car, and landing on a sincere therapy-speak payoff that
sounds like a real friend awkwardly confessing out loud.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    'I didn\'t forget your birthday—I put it in my calendar as "BUY CAKE," '
    "assumed it was for me, ate a gas-station muffin in my car, "
    "and honestly felt pretty seen."
)


def validate_entry(text: str) -> str:
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Entry length must be 1-200 characters, got {len(text)}.")
    lines = text.splitlines()
    if len(lines) != 1 or lines[0] != text:
        raise ValueError("Entry must be a single line with no line break characters.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
