"""Deterministic entrypoint for the one-sentence unsent text competition."""

from pathlib import Path
import os
import sys

MIN_LENGTH = 1
MAX_LENGTH = 240
OUTPUT_FILENAME = "entry.txt"

MESSAGE = (
    "i still have your spare reading glasses on my bookshelf, and i never "
    "mailed them back because i didn't want to ask for your new zip code"
)


def validate_message(text: str) -> str:
    """Validate that the entry is a clean, single-sentence line within bounds."""
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a single line with no newline characters.")
    if "  " in cleaned:
        raise ValueError("Entry must not contain consecutive spaces.")
    if not (MIN_LENGTH <= len(cleaned) <= MAX_LENGTH):
        raise ValueError(
            f"Entry length {len(cleaned)} is outside [{MIN_LENGTH}, {MAX_LENGTH}]."
        )
    return cleaned


def resolve_output_path() -> Path:
    """Return the output file path honoring MAKEFUN_OUTPUT_DIR when set."""
    configured_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured_dir) if configured_dir else Path("/output")
    return output_dir / OUTPUT_FILENAME


def write_entry(text: str, destination: Path) -> None:
    """Create destination parent directories and write the entry as UTF-8."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f"{text}\n", encoding="utf-8")


def main() -> int:
    entry = validate_message(MESSAGE)
    destination = resolve_output_path()
    write_entry(entry, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
