"""Release Notes From Real Life — one-line changelog entry.

Writes the final one-line release note to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, or /output when unset).
"""

import os
from pathlib import Path

TEXT = "BUG-1187 \u2014 Locked out again: keys inside, door shut, 6:40 p.m. Entry requires the window, as always."


def main() -> None:
    text = TEXT.strip()
    assert text == TEXT, "entry text must have no leading/trailing whitespace"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
