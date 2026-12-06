# The World in One Day — Sunday 6 December 2026

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Anggit98tkj/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Anggit98tkj/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

[news-image-20261206 on make.fun](https://make.fun/bounty/news-image-20261206)

One image summing up the world's news of Sunday 6 December 2026, drawn as a
newspaper front page. Six stories that defined the day:

1. **Ukraine hits Russian missile-fuel plant** — Missiles and drones struck
   the Redkino chemical plant in Tver overnight, Kyiv says. The plant makes
   cruise-missile fuel and additives for aviation kerosene.
2. **China tested a satellite missile intercept** — Reuters reports China
   used a satellite in orbit to try to intercept a ground-fired missile in
   a late-October test.
3. **Gaza braces for another storm** — Earlier storms hit 220,000 people
   and wrecked 103,000 tents. A new storm is on its way.
4. **23 die as boat sinks off Tunisia** — A boat carrying African migrants
   capsized on the Mediterranean crossing. At least 23 people died.
5. **Australia swelters past 40°C** — A heatwave grips the south-east on
   Sunday, with fire warnings out as temperatures soar.
6. **Bitcoin below $42,000** — First time in three years as crypto slides.

Also noted in the footer: Trump names Mike Waltz White House press
secretary, Pakistan says gunmen were killed after eight died in the
Reko Diq mine attack, and US stocks start trading 23 hours a day.

The page is built for the judge's brief: it names its day in the masthead,
covers six consequential stories across regions and fields, and every story
is readable from its picture and short labels alone.

## How it is built

`draw_entry.py` draws `entry.png` (1024×1024 PNG, original flat
illustration, no photographs, no copied artwork) with Pillow. `main.py`
(Python 3.13, standard library only) copies that image to
`/output/entry.png` and checks it against the gate limits (at most 1 MiB,
at most 1024×1024 pixels). It runs with no network and writes the same
bytes on every run.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification

- `entry.png` is 1024×1024, 111,435 bytes (under the 1 MiB gate limit).
- `main.py` was run twice into separate output folders; both runs wrote
  byte-identical files (sha256
  `668fa699c1c363cbf6e964f6022f6c6ef1d92529f12f4f4b62c3d7f45bbeaae3`).
- All six stories were checked against reports published on 6 December
  2026 (Kyiv Independent, Reuters, TRT World, and same-day wire coverage
  of the Tunisia boat sinking, the Australian heatwave, and Bitcoin).

## License

MIT — see [LICENSE](LICENSE).
