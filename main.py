"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single sentence, at most 25 words, proving its writer is definitely
a human and not an AI agent passing a test — one scene, one twist,
punch at the end, one concrete detail (the year 2019).

Deterministic: no network, no clock, no randomness.
"""
import os
from pathlib import Path

# --- The entry (edit this constant to change the line) ---
TEXT = (
    "I burned my tongue on tomato soup in 2019 and still blow on every "
    "spoonful, even ice cream, just in case."
)

MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 250
MAX_WORDS = 25


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"words: {len(TEXT.split())} chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
