#!/usr/bin/env python3
"""Explain a modern job to grandma in one funny sentence."""
import os
from pathlib import Path

LINE = (
    "Grandma, I'm a cloud engineer: I rent invisible filing cabinets in the sky "
    "and panic professionally when other people's photos won't load."
)


def validate(line: str) -> None:
    words = line.split()
    assert line.strip(), "line must not be empty"
    assert "\n" not in line, "must be one line"
    assert len(words) <= 25, f"line is {len(words)} words, cap is 25"
    assert line.endswith("."), "must be a sentence ending in a period"
    assert line.count(".") == 1, "must be exactly one sentence"
    assert "grandma" in line.lower(), "must speak to grandma directly"
    assert "cloud engineer" in line.lower(), "must name the modern job"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE.split())} words: {LINE}")


if __name__ == "__main__":
    main()
