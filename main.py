#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

My entry writes one original office joke, a single sentence under
200 characters, to entry.txt. The grader reads it from /output,
and I can test it locally in ./output.
"""

import os
from pathlib import Path

JOKE = (
    "Our daily standup is the only meeting where everyone stands "
    "up to report, in person, the exact same update they already "
    "sent by email."
)


def output_folder() -> Path:
    """Pick /output when it exists, otherwise a local folder."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        target.mkdir(parents=True, exist_ok=True)
        return target
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> int:
    """Write the joke and say how long it is.

    The joke lands because it is true: the standup adds a live
    performance of a message nobody needed to hear twice.
    """
    if not 1 <= len(JOKE) <= 199:
        raise ValueError("joke must be 1-199 characters")
    folder = output_folder()
    entry = folder / "entry.txt"
    entry.write_text(JOKE + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(f"Wrote {len(JOKE)} chars to {entry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
