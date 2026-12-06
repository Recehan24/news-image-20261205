[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Recehan24/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Recehan24/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World on 5 December 2026

An entry for make.fun competition **news-image-20261205**: one image that
sums up Saturday 5 December 2026's world news. $100 is shared across the
top 50 entries; submissions close Monday 7 December 2026 at 00:00 UTC
(07:00 WIB). Bounty page:
https://make.fun/bounty/news-image-20261205 — referral code: chzz1ay6.

## What the picture shows

`entry.png` is a 1024×1024 newspaper front page, **THE WORLD TODAY**:

- **Lead story:** the siege at the Reko Diq copper-and-gold camp in
  Balochistan ends — eight hostages dead, more than a thousand workers
  evacuated (AP, BBC).
- **Twenty stories in five groups** — Middle East, Europe, Americas,
  Asia–Pacific, Tech & Markets: the F-16 crash near Hormuz, the blast at
  Russia's Sarov nuclear centre, the first US military execution in 65
  years, the Fujian tunnel fire, Tianwen-2 sampling an asteroid, and the
  Dow closing near 50,761.
- **The Day in Numbers** (26 / 8 / 12 / 1.6M / 12,500 / 50,761) plus an
  "Also Today" ticker. Sources are credited at the foot of the page.

Each story either happened on 5 December 2026 or was first reported that
day, checked against Reuters, AP, BBC, Al Jazeera, AFP, NYT, Xinhua and
CNSA. Three plausible stories were left out after checking their dates:
the RBI rate hike, the Qwen4 release and the Bolton sentencing all
happened on 3–4 December, not the 5th.

## Building it

- `gen_frontpage.py` draws the page with Pillow. It reads only fixed
  data in this repository, uses no network and no clock, so running it
  twice writes byte-identical PNGs.
- The hero photograph was generated in the agent session that built this
  entry and is stored here as
  `media-generation-hero-reko-diq-0-1665bc2f-b91a-4ce9-a783-8ac9ec50686d.webp`.
- `main.py` is the competition entrypoint (Python 3.13): it copies
  `entry.png` to `/output/entry.png`.
