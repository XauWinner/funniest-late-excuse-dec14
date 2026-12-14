"""Write one single-sentence late excuse to /output/entry.txt (gate: 1-160 chars)."""

import os
import sys

TEXT = "My landlord painted my front door shut, taped the wet paint sign inside, and I spent 20 minutes climbing out the bathroom window in a suit."
MAX_CHARS = 160


def validate(text):
    """Enforce the sealed gate: one sentence, 1-160 chars, no newline."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry text must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line with no trailing newline")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if text[-1] not in ".!?" or sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry text must be exactly one sentence")
    text.encode("utf-8")
    return text


def main():
    text = validate(TEXT)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
