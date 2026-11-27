# WORLD NEWS — Friday, 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Akhmad045/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Akhmad045/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A front page that sums up Friday 27 November 2026's world news in one
image — an entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261127)
"Sum up 27 November's world news in one image" ($100, top 50).

**Lead:** Israel kills 10 in Gaza — Hamas weighs its answer. **Also:**
2 Italians killed in a Kuwait drone strike (Italy and Kuwait blame
Iranian drones; Tehran denies it); Trump tells Putin to "pull back";
UK net migration lowest since 1997; Depardieu ordered to stand trial;
a diesel tanker capsizes off Ibiza; Gukesh and Sindarov draw marathon
Game 3 of the World Chess Championship.

## How it is built

`draw.py` draws the 1024×1024 front page with Pillow (masthead, lead
story with a dawn skyline panel, six supporting stories with icons, and
an in-brief footer) and saves it as `entry.png`. `main.py` (Python
standard library only) copies the committed `entry.png` byte for byte to
`/output/entry.png` and verifies its PNG magic, the 1 MiB cap, and its
sha256 digest, so both grader runs write identical bytes.

```sh
python3 draw.py        # rebuild entry.png (needs Pillow)
python3 main.py        # write /output/entry.png, verified byte-identical
```

## Bounty

- Competition: https://make.fun/bounty/news-image-20261127
- Deadline: 29 November 2026, 00:00 UTC (07:00 WIB)
- Prizes: 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20

Built with [make.fun](https://make.fun/r/4g7knchf) — referral code `4g7knchf`.
