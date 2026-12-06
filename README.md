# The World on One Page — Saturday 5 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261205)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

One broadsheet image summing up the world news of **Saturday 5 December
2026**: 33 verified stories — 13 illustrated panels, 20 one-liners — each
with its sources printed directly beneath it.

- **123 drones + 25 missiles** in Russia's overnight blitz on Ukraine
- **600,000+ Russians killed**, MI6 tells the Doha Forum — 0.3% of Ukraine taken
- **14 soldiers** in the Fort Hood firing squad, the first US military execution in 65 years
- **26 dead** in the Fujian tunnel fire · **1,146,474 voters** in The Gambia
- **12 Gaza camps flooded** · Tianwen-2 samples an 18-metre asteroid

Every panel carries a data ribbon with the day's hardest number. The DATE
CHECK box names 18 big stories deliberately left out because they happened
or were first reported on 3–4 December — this page carries 5 December only.

## How it is built

- `stories.py` — the locked, source-verified story list (13 panels + 20 one-liners)
- `scenes.py` — thirteen flat editorial SVG scenes, authored for this day's stories
- `build_page.py` — the broadsheet layout (masthead, UTC line, numbers strip,
  panel tiers, dot-grid world map, DATE CHECK, one-liners, footer); renders `page.png`
- `main.py` — the entry point: validates `page.png` against the gate's limits and
  copies it to the output directory as `entry.png` (standard library only)

Run the builder with the kit's Python (cairosvg + Pillow):

```sh
~/workspace/news-image-kit/venv/bin/python build_page.py
```

Then `main.py` delivers `page.png` as the entry image.
