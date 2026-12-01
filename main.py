"""One-star review of Planet Earth.

Writes a single plain-text line (81 characters, no trailing newline)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
"""

import os
from pathlib import Path

ENTRY = "One star. 71% water and none of it drinkable without a filter. False advertising."


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly, with no trailing newline.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
