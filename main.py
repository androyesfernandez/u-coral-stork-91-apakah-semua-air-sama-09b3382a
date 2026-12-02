"""Apakah semua air sama? — writes the one-line answer to /output/entry.txt.

The answer fits the 140-char gate: 136 chars, no trailing newline.
"""

import os

LINE = "Tidak sama: air di restoran Rp15 ribu pakai gelas kaca, di warteg gratis gelas plastik—rasanya sama, yang mahal bukan airnya, gengsinya."

assert len(LINE) == 136, f"expected 136 chars, got {len(LINE)}"
assert len(LINE) <= 140, "line exceeds the 140-char gate"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
