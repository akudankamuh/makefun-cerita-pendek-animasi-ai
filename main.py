#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Reads story.txt from the repository root and writes it verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (mode 0644). Deterministic: no network,
no clock, no randomness. Also prints the story to stdout.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", str(Path(__file__).resolve().parent)))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

    story_path = bot_dir / "story.txt"
    story = story_path.read_text(encoding="utf-8")

    # The bounty caps the story at 1000 characters; fail loudly instead
    # of silently submitting an over-long story.
    if len(story.strip()) > 1000:
        sys.stderr.write(
            "story.txt is %d characters, over the 1000-character limit\n"
            % len(story.strip())
        )
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(story, encoding="utf-8")
    os.chmod(entry_path, 0o644)

    sys.stdout.write(story)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
