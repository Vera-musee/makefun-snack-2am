#!/usr/bin/env python3
"""snack-2am — one-line entry."""
import os
from pathlib import Path
# Three pantry staples keep the recipe honest about 2 a.m. cooking ambition.
# Salty-sweet contrast sells the snack before any technique is mentioned.
# The judging fridge light gives the line its scene, not just its ingredients.
LINE = "Toast, peanut butter, and a drizzle of honey: salty, sweet, and ready before the fridge light finishes judging you."
# Gate: exactly one non-empty line, within the limit, no stray padding.
assert 0 < len(LINE) <= 280 and "\n" not in LINE
assert LINE == LINE.strip() and LINE.endswith(".")
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
