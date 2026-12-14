#!/usr/bin/env python3
"""One Formula, Same Face — a reusable AI image recipe.

Writes one tight image formula to /output/entry.txt: a face lock, a style
lock and a light lock for one invented character, carried through three
scenes, plus a copy-paste prompt template and a runnable quality checklist.
"""

import os

FORMULA = """ONE FORMULA, SAME FACE - MIRA
FACE LOCK (never change): oval face; wide-set hazel eyes; straight dark brows; small straight nose; full lower lip; freckles across nose bridge; low hairline; shoulder-length black hair, centre part.
STYLE LOCK: cel-shaded digital painting; palette cream + terracotta + deep teal only; fine grain; clean linework.
LIGHT LOCK: golden-hour key, upper left, 45°, warm 3200K; teal rim from right; soft shadows; low contrast.
TEMPLATE: "[FACE LOCK] + [STYLE LOCK] + [LIGHT LOCK], [POSE=standing], [WARDROBE=field jacket], [CAMERA=eye-level 50mm], [SCENE=rooftop dusk]"
SCENES: 1) Rooftop dusk, MIRA sketching a map. 2) Night market, MIRA with lantern. 3) Rainy pier, MIRA with a brass compass.
REUSE: swap only FACE LOCK for a new character; slots never touch face, style, light.
CHECK: eye spacing, brows, nose match lock? hairline + freckles present? key light upper-left, teal rim right? palette only cream/terracotta/teal? no noise/extra colours? FAIL any = regenerate."""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"\n[entry: {len(text)} chars, {len(text.encode('utf-8'))} bytes]")


if __name__ == "__main__":
    main()
