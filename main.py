"""Write the washing machine's one-line excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I took the grey sock with the loose elastic: you run me at midnight, "
    "ignore my unbalanced thumping, then call me haunted when I finally "
    "collect rent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1 to 160 characters, got {len(LINE)}"
    assert "\n" not in LINE, "line must not contain a newline"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
