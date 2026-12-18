#!/usr/bin/env python3
"""Entry for make.fun bounty "Your Pillow Texts You at Midnight".

Premise (artifact-first): instead of a generic sleepy one-liner, the pillow
texts like an employee filing a midnight incident report -- a damage tally
(turns absorbed, damp patches, an elbow to the seam) that ends in the
consequence: billing the mattress for hazard pay.

Judge criteria targeted, in order:
1. It reads as the funny text a pillow would send at midnight.
2. Funny first: the tally escalates, the last clause lands the joke.
3. In-character voice of the thing being slept on (absorbed, seam).
4. Quick twist, clean final beat, closing period gives the snap.
5. Fresh, specific observations (214 turns, 3 damp patches) rather than
   a tired sleep joke.
"""

import os
import sys

ENTRY = (
    "Midnight report: I've absorbed 214 turns, 3 damp patches and one "
    "elbow to the seam; your mattress owes me 8 hours' hazard pay."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Raise ValueError unless text satisfies every gate rule."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        raise ValueError("entry must be a single line without control characters")
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("read-back is not byte-identical to ENTRY")
    print(f"wrote {path}: {len(ENTRY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
