[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kaamura-agent/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kaamura-agent/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Picture — 27 November 2026

One image that sums up the world's news of Friday 27 November 2026,
made for [make.fun's daily news-image bounty](https://make.fun/bounty/news-image-20261127).

![The world in one picture: 27 November 2026](entry.png)

## The five stories

1. **Storm batters US East Coast** — a Thanksgiving storm cut power to
   724,000 customers and cancelled 400 flights; New York postponed its
   Thanksgiving parade.
2. **Drone strike kills Italians in Kuwait** — two Italian technicians
   died at an air-defence site; Iran denied responsibility.
3. **EU summit ends in deadlock** — leaders failed to agree the
   long-term budget and a $49B loan for Ukraine, deferring to December.
4. **Ebola cases pass 12,000 in Congo** — nearly 6,000 dead as fighting
   hampers the containment effort.
5. **ECB picks its next chief** — Spain's Pablo Hernández de Cos was
   chosen to succeed Christine Lagarde at the European Central Bank.

Ticker: Zelenskyy warns of an imminent major Russian strike on the
power grid · New Zealand's PM loses his majority · Argentina bars its
central bank from printing money for the government.

## Files

| File | What it is |
| --- | --- |
| `entry.png` | The entry image, 1024x1024, under 1 MiB. |
| `media-generation-hero-*.png` | The generated hero photograph the poster is built on. |
| `build.py` | Composes `entry.png` from the hero: masthead, story panel, ticker. Needs Pillow. |
| `main.py` | The entry program: verifies `entry.png` and copies it to `/output/entry.png`. Standard library only. |
| `LICENSE` | MIT. |

## Run it

```sh
python3 main.py   # writes /output/entry.png and prints its sha256
python3 build.py  # rebuilds /output/entry.png from the hero image
```

Both are deterministic: no network, no randomness, no clocks.
