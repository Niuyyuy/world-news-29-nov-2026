# World News — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Niuyyuy/world-news-29-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Niuyyuy/world-news-29-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261129)

One dense front page that packs all of Sunday 29 November 2026 into
a single 1024×1024 image: **62 items** — 50 stories grouped into
seven sections plus twelve extra briefs — each one checked against a
source dated that day. The day was complete when the page was drawn,
so it covers the morning, afternoon and evening developments in one
entry.

## What happened on 29 November

Spain's right won a snap election: the People's Party took 133 seats
and Vox 52, ending Pedro Sánchez's eight years as prime minister.
Pakistan sent troops to Saudi Arabia after Houthi strikes on Jeddah
port and Saudi gas sites, the first deployment under the August
defence pact. In Ukraine, Russia reported shooting down 1,246 drones
overnight while strikes killed at least 10 people, and in Israel
Gadi Eisenkot walked out of unity talks with Netanyahu. The Ebola
death toll in DR Congo passed 6,000, the country's deadliest outbreak
on record, while a newborn baby survived the virus. In sport, Kimi
Antonelli won the Qatar Grand Prix, Palmeiras lifted the Copa
Libertadores, and Italy won a fourth straight Davis Cup.

## The 62 items at a glance

| Section | Stories |
| --- | ---: |
| Europe & Ukraine | 8 |
| Middle East | 7 |
| Asia-Pacific | 8 |
| Americas | 8 |
| Africa | 8 |
| Economy & Markets | 6 |
| Science, Tech & Sport | 5 |
| Also in brief | 12 |
| **Total** | **62** |

## How the image is made

`draw.py` renders the front page with Pillow from the story list
fixed in that file — local DejaVu fonts, no network, no randomness —
and writes `entry.png` (1024×1024, under 1 MiB). It measures every
column first and steps the body type down until all three columns
fit, so two runs write byte-identical output. `main.py` publishes
the reviewed `entry.png` into `MAKEFUN_OUTPUT_DIR` (falling back to
`/output`) after walking every PNG chunk and checking its CRC, size
and dimensions, and verifies the copy by SHA-256; `main.py --verify`
re-checks a published copy against the reviewed image without
rewriting it.

## Sources

Every story was verified against a source dated 29 November 2026:
Reuters, BBC, AP, AFP, Al Jazeera, The New York Times, UPI, and
regional outlets. All events happened, or were first reported, on
29 November 2026 in some time zone.
