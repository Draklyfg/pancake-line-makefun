#!/usr/bin/env python3
"""Weekend pancake line, kept short enough to stick on the fridge."""

import os
from pathlib import Path

# My batter rule: thick enough to mound, loose enough to spread slowly.
ENTRY = (
    "Whisk 200g flour to 150ml milk (4:3), 2 tsp baking powder, pinch salt, "
    "1 egg; rest 10 min, fry on medium-low till bubbles pop and edges set, "
    "flip 1 min, then crown with brown butter and flaky salt."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the line is the whole entry.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
