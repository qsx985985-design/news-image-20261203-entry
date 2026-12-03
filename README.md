# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/qsx985985-design/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/qsx985985-design/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered on [make.fun](https://make.fun/bounty/news-image-20261203) for the news-image-20261203 bounty.

A newspaper front page that sums up Thursday 3 December 2026 in one
image (1024×1024 PNG). Six real stories from the day, drawn and laid out
in this session with Pillow (`draw.py`); the entry program (`main.py`,
standard library only) copies the finished image to `/output/entry.png`.

## The stories

1. **Kyiv — War in Ukraine.** Russian drones struck Kyiv; a drone came
   down beside the German embassy in the historic centre, shattering
   windows and setting cars on fire. Eight people were killed in the
   capital and 24 across Ukraine in the day's strikes (BBC, Reuters, AP).
2. **Washington — Epstein files bill.** The US Senate unanimously passed
   the Epstein Files Transparency Act II, a day after the House approved
   it 419–4. The bill, letting survivors, states and lawmakers sue for
   withheld Epstein records, now goes to President Trump (NPR, CNN, AP).
3. **Beijing — Kim's state visit.** North Korean leader Kim Jong Un's
   first state visit to China in 44 years — a red-carpet welcome, talks
   with Xi Jinping and a state banquet — ended with pledges of closer
   political, economic and security ties (Reuters).
4. **Cape Town — Funeral fraud probe.** Western Cape police confirmed
   122 bodies recovered in an alleged funeral-parlour fraud: families
   were given ashes and cremation certificates now believed fraudulent.
   Thirty bodies have been identified; four fraud cases opened (BBC,
   Cape Times).
5. **Port Moresby — Bougainville.** Papua New Guinea's parliament voted
   81–25 against ratifying Bougainville's 2019 independence referendum
   (97.7% in favour), short of the 75% needed. PM Marape offered a
   15-year path of enhanced self-government; President Toroama vowed
   the independence push continues (AFP, RNZ, PINA).
6. **Chess — World Championship.** Gukesh drew Game 7 against Sindarov,
   keeping the world title match level (India Today).

## Files

- `entry.png` — the image (1024×1024, drawn by `draw.py`)
- `draw.py` — the program that draws the front page (run locally)
- `main.py` — the entry program: copies `entry.png` to the output dir
- `README.md`, `LICENSE` (MIT)

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both runs write byte-identical output.
