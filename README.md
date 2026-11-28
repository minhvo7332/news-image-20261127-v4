# Friday 27 November 2026 — The World in One Page v4

One image that sums up Friday 27 November 2026: the EU summit deadlock
over Ukraine funding, the climbing Gulf tensions, Russia's 155-drone night
over Ukraine, and 22 more stories from six continents, with a numbered
world map and a ticker of the rest of the day.

## Files

- `entry.png` — the front page, 1024x1024, rendered by `draw_frontpage.py`
- `draw_frontpage.py` — the renderer (Pillow; run it to rebuild the image)
- `main.py` — the entrypoint: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`

## Run

```sh
python3 main.py
```

or with an explicit output directory:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program checks the PNG magic bytes and the 1 MiB cap, then writes
`entry.png` with mode 0644. It runs offline and is byte-identical on
every run.

## Stories

25 stories, all events of 27 November 2026 as reported that day: Brussels,
the Strait of Hormuz, Kyiv, Kuwait, Madrid, Wellington, eastern DRC and
Karachi are marked 1-8 on the map. Headlines are the author's own summaries
of the day's wire reporting.
