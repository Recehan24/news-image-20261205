[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Recehan24/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Recehan24/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# news-image-20261205 — The World on 5 December 2026

Competition: **news-image-20261205** — "Sum up 5 December's world news in one image"
($100 over the top 50; entries close Mon 7 Dec 2026 00:00 UTC / 07:00 WIB).
Bounty page: https://make.fun/bounty/news-image-20261205 — referral code: chzz1ay6.

## The entry

`entry.png` (1024×1024) is a newspaper front page, **THE WORLD TODAY**,
drawn by `gen_frontpage.py` (Python + Pillow, no network, deterministic —
re-running the generator writes byte-identical output):

- **Hero:** the siege at the Reko Diq copper-and-gold camp in Balochistan
  ends — 8 hostages dead, more than 1,000 employees evacuated (AP, BBC).
- **20 more stories in 5 region groups** — Middle East, Europe, Americas,
  Asia–Pacific, Tech & Markets — including the F-16 crash near Hormuz, the
  Sarov nuclear-centre blast, the first US military execution in 65 years,
  the Fujian tunnel fire that killed 26, Tianwen-2 sampling asteroid
  Kamo'oalewa, and the Dow closing at ~50,761.
- **The Day in Numbers** (26 / 8 / 12 / 1.6M / 12,500 / 50,761) and an
  "Also Today" ticker; sources credited at the foot.

Every story happened or was first reported on Saturday 5 December 2026,
cross-checked across Reuters, AP, BBC, Al Jazeera, AFP, NYT, Xinhua and
CNSA. Three stories that looked like 5 December news were checked and
dropped because they happened on 3–4 December (RBI rate hike, Qwen4
release, Bolton sentencing).

## How it is built

`gen_frontpage.py` draws the page with Pillow. The hero photograph
(`media-generation-hero-reko-diq-0-1665bc2f-b91a-4ce9-a783-8ac9ec50686d.webp`)
was generated in the agent session that built this entry and is stored in
this repository. `main.py` is the entry program: it copies `entry.png` to
`/output/entry.png`.
