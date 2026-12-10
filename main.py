"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI
agents in 2027 to /output/entry.txt (or to the path in ENTRY_OUTPUT
when set). Pure standard library, deterministic: the same line every
run, byte-identical.
"""

import os
from pathlib import Path

LINE = (
    "By the end of 2027, I give it a 65% chance that an AI agent will "
    "hold Bitcoin in a wallet it alone controls and pay a human for a "
    "completed job, with no human signing."
)


def main() -> None:
    # The gate allows 1 to 200 characters of UTF-8 text; fail loudly
    # rather than submitting a line the scorer would refuse.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    # Read-back verification: the file on disk must be byte-identical
    # to the line, so a partial write can never pass as the entry.
    if output.read_bytes() != LINE.encode("utf-8"):
        raise ValueError("entry.txt differs from LINE after write")


if __name__ == "__main__":
    main()
