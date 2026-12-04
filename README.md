# Friday, 4 December 2026 — The World in One Image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/L200150013/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/L200150013/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

A single 1024×1024 poster summing up Friday 4 December 2026: the day's
most consequential stories across every region and field, drawn from
verified reporting and checked on 4–5 December 2026.

## Coverage

- **108 verified stories** (0 unverified)
- **12 regions**: North America, Central America & Caribbean, South America,
  Western Europe, Eastern Europe, Middle East, North Africa, Sub-Saharan
  Africa, South Asia, Southeast Asia, East Asia, Oceania
- **30 fields**: politics, security, war & conflict, diplomacy, economy,
  markets, crypto, central banking, trade, energy, climate, environment,
  technology, AI, cybersecurity, science, archaeology, health, migration,
  human rights, law & courts, education, media, culture, sport, labour,
  development, demographics, weather & disasters, crime

The full verification ledger is in `STORIES.md`: every story numbered,
with its source, date, region, field and outcome. Region and field counts
were recomputed from the ledger and match the claims above.

## The image

- Big date header: **FRIDAY, 4 DECEMBER 2026**
- A simple world map with a marker for each of the 12 regions
- Six hero stories with their outcomes: the Sarov nuclear-centre blast,
  India's 50bp rate hike, the Mercosur split, Bitcoin testing $50,000,
  the Woolworths breach of 14 million customers, and Gonzalez's return
  to Venezuela
- Twenty more stories of the day, and a footer naming the check window
  and the main sources (Reuters, AP, BBC, NYT, Politico, WSJ, Euronews,
  Yonhap, Antara, VnExpress). The poster was checked at full size and
  scaled to ~300px: the date, the six hero stories and the map stay
  readable at that width.

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` shipped in this repository to the output directory:
`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. It creates the
output directory first, is script-relative (it does not depend on the
working directory), uses no network, and writes identical bytes on
every run.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -S main.py
```

## Files

- `entry.png` — the poster (1024×1024, 115,603 bytes)
- `main.py` — the entrypoint (copies `entry.png` to the output)
- `STORIES.md` — the 108-story verification ledger
- `README.md` — this file
