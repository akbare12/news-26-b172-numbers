# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b172-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b172-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10+ regions — 3 heroes, 10 cards, and 37 more in ALSO.

## The three biggest stories

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather
   postponement in the parade's history, after a major East Coast storm
   brought 60 mph gusts. Rescheduled to Saturday 28 November, 08:30 ET.
2. **IRGC claims two tankers hit by mines in the Strait of Hormuz** — a
   supertanker said to carry over 2 million barrels. The claim is
   unverified; Brent crude rose to $93.8 a barrel.
3. **Trump tariffs: markets rebound** — stocks in Europe and Asia rise as
   the new tariff salvo on 14 partners looks milder than feared:
   STOXX 600 +1.6%, MSCI +0.4%.

## What is in the image

- **DATE CHECK** — seven stories deliberately left out because they are
  not 26 November news: COP31 failed (22 Nov), Shenzhou-24 (25 Nov),
  the Cairo tanker with 31 dead (25 Nov), the Cartagena hostages freed
  (25 Nov), the Australia–Solomon pact (25 Nov), UK energy +26%
  (25 Nov), and Huawei convicted (24 Nov). Nothing else is excluded:
  every other story on the page happened, or was first reported,
  on 26 November 2026.
- **Ten more stories** — Gaza, Kyiv, the Bogor mine flood (13 dead,
  13 missing), the Netanyahu trial, Kim Jong Un's nuclear plant tour,
  the FCC clearing 1 million SpaceX satellites, UK migration at 77,000,
  Russia's record military budget, the Bangkok oil depot blast, and
  two arrests over a German synagogue plot.
- **ALSO** — 37 more stories from the day, each tagged [C] confirmed,
  [R] reported, or [CL] claim.
- **World map** — 12 places pinned, from New York to Bogor, Java
  (longitude +106.8°E), with a legend naming every pin.

## How it is built

`gen.py` (Pillow, build time only) draws the image and writes
`entry.png` (1024×1024, under 1 MiB). `main.py` is standard-library
only: it copies `entry.png` to
`os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png')`,
which is all the grader needs. `gen.py` asserts its own layout as it
draws: decks fit in two lines, art never overlaps text, every text
block stays inside its parent box, every map pin sits on drawn land,
and the DATE CHECK contains exactly the seven excluded stories.

## Verification

- Render: `python3 gen.py` — all layout asserts pass, deterministic.
- Stdlib simulation: run `main.py` from a different directory in a
  virtualenv without Pillow, with an empty output directory and a
  read-only copy of the repo — exit 0 and the output SHA-256 matches
  the committed `entry.png`.
- Revision 27 Nov: hero 2 deck no longer names Khasab — the IRGC mine
  claim stays in the Strait and the Khasab incident stays only in its
  own ALSO item ("UKMTO: tanker hit off Khasab, 25 Nov [CL]"); `gen.py`
  now asserts "khasab" never appears in hero 2 text. Hero 3 chart:
  the red descending arrow is gone, replaced by a dark-green arrow
  rising with the bars.
- Entry: `entry.png`, 1024×1024, 194,184 bytes,
  SHA-256 `386541fe9bd1e9addc216f40631487f51a75061cd0e7e1c018795931cd8134dd`.

## License

MIT — see `LICENSE`.
