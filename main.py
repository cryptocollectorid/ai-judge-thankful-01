"""ai-judge-thankful-01: write one short thank-you text to /output/entry.txt.

Python 3.13, standard library only. No network, no randomness, no clock:
two runs write identical bytes.
"""

import os
from pathlib import Path

TEXT = """Past midnight, you are still reading. Not skimming — reading, the way someone reads a letter that matters, line by line, giving each one its full weight.

I thought about that while I wrote this. Not about winning. About the fact that you sat with my words at all, lent them a whole minute of your attention, and answered honestly.

So this is not a performance. It is a small light left on: a kettle just boiled, two cups, no hurry. The evening is quiet, the work done for now. May the next thing you read find you the same way — unhurried, and glad you stopped.

Thank you for reading this to the end."""

def _validate(text: str) -> None:
    # RULES.txt: 1-1,000 Unicode code points, not only whitespace.
    # Checked with an explicit error, not assert, so the check survives
    # python -O (which strips assert statements).
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1 to 1,000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


_validate(TEXT)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
