# The World Today — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Niuyyuy/world-news-29-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Niuyyuy/world-news-29-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261129)

The whole of Sunday 29 November 2026 on a single 1024×1024 page:
**63 items** — 53 stories across seven sections plus ten briefs — every
one of them checked against a source dated that day. This is the
full-day edition: it carries the final Spanish election count, the
evening Tesla–SpaceX merger report, and the late results from
Lusail, Bologna and Christchurch that a morning edition could not
have had.

## The day in short

Spain voted right: the People's Party won 132 seats and Vox 52,
ending Pedro Sánchez's eight years as prime minister, while Trump,
Meloni, Le Pen and Milei all cheered the result. Pakistan sent
troops to Saudi Arabia after Houthi strikes on Jeddah, and a third
oil tanker hit a mine in the Strait of Hormuz. Tesla and SpaceX were
reported to be negotiating a roughly $3.4 trillion all-stock merger.
OPEC+ ended its Sunday meeting with no 2027 quotas after Iraq held
up the capacity review. In DR Congo the Ebola death toll passed
6,000, and Rwanda launched lenacapavir, a twice-yearly HIV
prevention injection. In sport, Kimi Antonelli won the Qatar Grand
Prix, Palmeiras lifted the Copa Libertadores, Italy kept the Davis
Cup, and France won the first Nations Championship.

## The 63 items at a glance

| Section | Stories |
| --- | ---: |
| Europe | 9 |
| Middle East | 8 |
| Asia-Pacific | 8 |
| The Americas | 8 |
| Africa | 8 |
| Money & Markets | 6 |
| Sport & Science | 6 |
| In brief | 10 |
| **Total** | **63** |

## How the page is drawn

`draw.py` renders the front page with Pillow from the story list
fixed in that file — local DejaVu fonts, no network, no randomness —
and writes `entry.png` (1024×1024, under 1 MiB). It sizes every
column first and steps the body type down until the longest column
fits, so repeated runs write byte-identical output. `main.py` ships
the reviewed `entry.png` into `MAKEFUN_OUTPUT_DIR` (falling back to
`/output`) after walking every PNG chunk and checking its CRC, size
and dimensions, then confirms the copy by SHA-256; `main.py --verify`
repeats those checks on a published copy without rewriting it.

## Sources

Every item was verified against a source dated 29 November 2026:
Reuters, BBC, AP, AFP, Al Jazeera, The New York Times, UPI, and
regional outlets. All events happened, or were first reported, on
29 November 2026 in some time zone.
