# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/A156413/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/A156413/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up the world's news of Sunday, 29 November 2026: Taiwan's local elections end with the KMT on 11 of 22 cities and counties and the DPP doubling its haul to 10, flipping Taichung and five other seats, while voters back nuclear power in a referendum, 7.43m to 4.56m; Spain votes in a snap election with the PP leading the polls at about 31.5% and a PP-Vox majority projected; Russian drone attacks kill at least 10 across Ukraine while Moscow claims a near-record 1,246 Ukrainian drones downed overnight; Iran says two tankers struck naval mines in the Strait of Hormuz as OPEC+ meets on output; stocks post their best week in over a year with the S&P 500 up 1.6% and Shanghai up 3.7%; France slips into technical recession; and the inaugural Nations Championship rugby final pits France against South Africa at Twickenham. Also today: 14 migrants die off Spain's Canary Islands, Kuwait summons Iran after a drone strike, Pakistan and Turkey pledge to defend Saudi Arabia, Uganda starts an mRNA Ebola vaccine trial, and Black Friday online sales hit a record $13.1bn.

## Build & verify

The poster is drawn by `draw_poster.py` (needs Pillow and the DejaVu
fonts) and saved as `entry.png`; regenerate it with:

```sh
python3 draw_poster.py
```

Then check the shipper the same way the grader runs it — twice, to
confirm the output is byte-identical, and once with a custom output
directory:

```sh
python3 -P -s main.py
python3 -P -s main.py   # same bytes as the first run
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
ls -l /output/entry.png   # mode 0644, 1024x1024
```

`main.py` uses only the standard library: it verifies the bundled
`entry.png` really is a 1024×1024 PNG, copies it byte for byte, checks
the copy's length and mode (0644), and reports the size.

## Run it

```sh
python3 main.py
```

It writes the image to `/output/entry.png` (1024×1024 PNG). The poster itself is drawn locally by `draw_poster.py` (Pillow + DejaVu fonts) and committed here as `entry.png`; `main.py` only copies it, using the standard library alone, so the program runs in a bare Python sandbox.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vr99z7h1&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
