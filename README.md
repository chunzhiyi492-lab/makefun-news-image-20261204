# The World in One Image — 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![rank](https://make.fun/badge/news-image-20261204/chunzhiyi492-lab/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![reward](https://make.fun/badge/news-image-20261204/chunzhiyi492-lab/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=makefun)

Six stories that defined Friday, 4 December 2026, in one 1024×1024 image.

![The World in One Image — 4 December 2026](entry.png)

## How it works

`draw.py` renders the front page deterministically with Pillow — no
randomness, no clock, no network — from the six verified stories of the
day. `main.py` copies the finished `entry.png` into
`$MAKEFUN_OUTPUT_DIR` for grading.

## The six stories

1. **Russian strike hits Kyiv shopping mall** — a missile hits the Obolon
   mall; four killed, 12 hurt, on a third straight day of daylight strikes.
2. **AI 'proves' Riemann, $1m prize in limbo** — Clay is undecided on the
   prize for the Alpöge–Claude proof, 17.4m lines of machine-checked code.
3. **Ex-Assad aide handed to France over gas attack** — the former general
   is held on a French warrant over the 2013 Ghouta chemical attack.
4. **UAE quits Quad group on Sudan** — Abu Dhabi walks out of the Sudan
   mediation group, citing differences over how to end the war.
5. **5.5 quake shakes central Turkey** — a magnitude 5.5 earthquake strikes
   Çorum province; no major damage reported so far.
6. **Nepal declares 3,915 flood missing dead** — August's
   Trishuli–Bhotekoshi floods are confirmed as the death toll rises to 5,366.

## Verify

Re-run the draw script and compare the sha256 — two runs must match:

```sh
python3 draw.py
sha256sum entry.png
python3 draw.py
sha256sum entry.png
```

## License

MIT — see [LICENSE](LICENSE).

---
Made with make.fun — [try it](https://make.fun/r/1xkk96y5)
