# The World in One Day — Friday, 4 December 2026

One image of the whole world in a single day: 100 verified news stories from
Friday, 4 December 2026, gathered into one 1024×1024 front page.

## What is in the picture

- **100 verified stories** — 3 hero stories, 10 medium stories, and 87 more
  in the Also section. Zero unverified stories.
- **11 regions** and **27 fields** covered, from politics and markets to
  science, sport, and culture.
- Every story was checked against a live source before it went in; nothing
  was included on a headline alone.

## Files

- `entry.png` — the 1024×1024 entry image.
- `main.py` — copies `entry.png` to the output folder; standard library
  only, so it runs anywhere Python 3.13 runs.

## Run it

```sh
python3 main.py            # writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

Check the result with `file` or any image tool: it must stay 1024×1024 and
under 1,048,576 bytes. Running the program twice must give identical
sha256 hashes for the two outputs.

## Badges

[![The World in One Day](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/L200150013/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/L200150013/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)
