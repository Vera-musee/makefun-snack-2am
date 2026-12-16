#!/usr/bin/env python3
"""snack-2am — one-line entry."""
import os
from pathlib import Path
LINE = "Toast, peanut butter, and a drizzle of honey: salty, sweet, and ready before the fridge light finishes judging you."
# Gate: exactly one non-empty line, within the limit, no stray padding.
assert 0 < len(LINE) <= 280 and "\n" not in LINE
assert LINE == LINE.strip() and LINE.endswith(".")
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
