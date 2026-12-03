# The World in One Page — Verified Edition: Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/17T-ProGimank/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/17T-ProGimank/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the [news-image-20261203 bounty](https://make.fun/c/news-image-20261203):
sum up Thursday 3 December 2026's world news in one image. Referral code
`m4psg5rh` — https://make.fun/r/m4psg5rh

## What it is

A single 1024×1024 poster, **"The World in One Page — Verified Edition"**,
built from wire reporting available by 00:17 UTC on 3 December 2026:

- **Masthead** with the date, THURSDAY 3 DECEMBER 2026, prominent.
- **3 hero stories**: the US Senate sending the Epstein Files Transparency
  Act II to Trump; Russian drones killing 8 in Kyiv and damaging the German
  embassy; Kim Jong Un and Xi Jinping deepening ties on day 2 of Kim's first
  state visit to China.
- **22 numbered grid stories** across 7 regions, each with a certainty badge
  (CONFIRMED / OFFICIAL / REPORTED / CLAIM) and a named source.
- **15 more stories** in "Also on 3 December".
- **A pinned world map** (10 pins), a "Day in UTC" timeline, a "Day in
  Numbers" strip, a markets ticker, and a sources footer.
- **A DATE CHECK box** listing stories checked and deliberately dropped as
  stale or wrong-dated (Alaska M7.5 quake, Mexico M6.8 quake, the WaPo
  Iran–Starlink report, and the 1 December deaths of Buffett and Caine, shown
  only as 2 December reactions).

All ~17 illustrations are drawn vector-style with Pillow primitives — no
photographs, no copied artwork.

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` from this repository to `$MAKEFUN_OUTPUT_DIR/entry.png`,
verifying the PNG magic bytes, the 1 MiB size limit, and the 1024×1024
dimensions from the PNG header before writing. It runs twice and writes
identical bytes both times — no network, no randomness.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`render.py` is the local build script that drew `entry.png` (Pillow, local
use only — the graded program never imports it). `methodology.md` records
every story, its source, and the date-check decisions.

## Files

| File | What it is |
| --- | --- |
| `main.py` | Graded entry program (stdlib only) |
| `entry.png` | The poster, 1024×1024, under 1 MiB |
| `render.py` | Local render script that drew the poster |
| `methodology.md` | Story list, sources, verification notes |
| `LICENSE` | MIT |
| `.makefun/owner.json` | Wallet claim for the entry |
