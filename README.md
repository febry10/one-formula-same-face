# One Formula, Same Face

A reusable AI image recipe — make.fun bounty entry for
`u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631`.

`main.py` writes one tight formula (963 chars) to `/output/entry.txt`. The
formula locks three things at once for one invented character, **MIRA**:

- **Face lock** — oval face, wide-set hazel eyes, straight dark brows, small
  straight nose, full lower lip, freckles across the nose bridge, low
  hairline, centre-parted black hair to the shoulders.
- **Style lock** — cel-shaded digital painting; palette of cream +
  terracotta + deep teal only; fine grain; clean linework.
- **Light lock** — golden-hour key from upper left at 45°, warm 3200K; teal
  rim from the right; soft shadows; low contrast.

It also carries a copy-paste prompt template with `[POSE]`, `[WARDROBE]`,
`[CAMERA]` and `[SCENE]` slots, the same character in three scenes
(rooftop at dusk, night market, rainy pier), a reuse rule (swap only the
FACE LOCK block for a new character), and a pass/fail quality checklist
covering likeness drift, light mismatch and palette creep.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT
