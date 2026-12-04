# The World in One Page — Friday, 4 December 2026: 40 Stories, 10 Regions, 1 Map

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xiaoli-fff/news-image-20261204-v2/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xiaoli-fff/news-image-20261204-v2/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

**40 stories · 10 regions · world map + numbered pins · UTC timeline · trust legend · illustrated**

One newspaper front page summing up Friday, 4 December 2026 — forty real,
dated stories from ten regions, drawn as a single 1024×1024 image.

## What is on the page

- **Lead story:** Kim Jong Un comes home at dawn aboard his armoured
  train, closing his first state visit to China since 1982, with a drawn
  illustration strip (rising sun, frontier gate, armoured train) and
  three fact chips. This fixes the v1 error: arriving in Beijing was
  1 December news — returning home is the 4 December event, reported
  that day by Reuters from KCNA.
- **World map:** a schematic map with 10 numbered red pins marking the
  day's key locations — Pyongyang, Kyiv, Habboush, New Delhi, Washington,
  Caracas, Johannesburg, Sydney, Jayapura and Seoul — with a key naming
  each place and what happened there.
- **UTC timeline:** the whole day, 00:00–24:00 UTC, with eight event ticks
  from Kim's dawn return at 00:30 to Trump's TSMC appearance at 19:05.
- **40 dated stories:** four per region (Middle East, Europe, Asia, India,
  USA, Latin America, Africa, Oceania, Tech, Sport). Every story shows its
  date (4 Dec 2026) and UTC time, a small pictogram, and a trust mark:
  ● confirmed by 2+ wires, ◐ one source, ○ unconfirmed claim.
- **Footer:** the trust-mark legend and the wire sources used.

## Run it

```sh
python3 main.py            # writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
python3 draw_frontpage.py  # re-render entry.png from scratch (deterministic)
```

`main.py` only copies the image baked into this repo; it needs no network
and produces identical bytes on every run. `draw_frontpage.py` renders the
page with Pillow from the hardcoded story list — no network, no clock reads.
