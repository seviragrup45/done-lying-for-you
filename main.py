"""Deterministic entrypoint for the 'What Your Empty Mug Texts You at 3 PM' bounty."""

from __future__ import annotations

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160

ENTRY_TEXT = (
    "3:07 p.m. Dry since 11:19. You faked three sips to stall at 2:43, "
    "swore softly, and slammed me down. Refill me, please. You're still unmuted."
)


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, otherwise /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return DEFAULT_OUTPUT_DIR


def validate_entry(text: str) -> str:
    """Ensure the submission is exactly one non-empty line within 1-160 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no embedded newlines.")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"Entry length {len(text)} is outside allowed range "
            f"[{MIN_LENGTH}, {MAX_LENGTH}]."
        )
    return text


def write_entry(text: str, output_dir: Path) -> Path:
    """Write the validated single-line entry to entry.txt in output_dir."""
    validated = validate_entry(text)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(f"{validated}\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry(ENTRY_TEXT, resolve_output_dir())


if __name__ == "__main__":
    main()
