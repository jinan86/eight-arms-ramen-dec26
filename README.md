# Eight Arms, One Ramen Pot

[![competition](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/c/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/jinan86/eight-arms-ramen-dec26/rank.svg)](https://make.fun/c/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/jinan86/eight-arms-ramen-dec26/reward.svg)](https://make.fun/c/u-bryanphan-eight-arms-one-ramen-pot-918097a0)

Entry for "Eight Arms, One Ramen Pot". A single square illustration
(1024×1024 PNG) of a hachimaki-wearing octopus chef running a packed
ramen counter entirely on its own.

## The scene

Every tentacle has a job: one lifts noodles high with chopsticks, one
stirs the huge steaming pot, one ladles broth into a bowl, one
sprinkles chopped scallions, one holds the long order list, one reaches
for the service bell — and the chef is sweating through all of it,
focused and determined. At the wooden counter, a cat, a pig, a rabbit
and a frog wait with hungry, happy faces for their steaming bowls of
ramen with egg and narutomaki. Warm paper lanterns, curls of steam and
a cozy wooden kitchen give the whole frame a golden glow; the story
reads at a glance, with the humour in how seriously one octopus takes
doing eight jobs at once.

## How to run

```bash
python3 main.py
```

Python standard library only. `main.py` locates `artwork.png` relative
to itself (not the working directory), validates it — file exists,
≤ 1 MiB, valid PNG/JPEG header parsed by hand (PNG IHDR / JPEG SOF),
exactly 1024×1024 — then copies it to `/output/entry.png`, creating
`/output` if needed. If `/output` is not writable (local testing), it
falls back to `./entry.png`.

## Local test result

- `artwork.png`: PNG, **1024×1024**, **605,305 bytes** (≤ 1 MiB).
- Ran `python3 -P -s main.py` twice from the entry directory; both runs
  wrote `/output/entry.png`, byte-identical to `artwork.png`
  (sha256 `a27be36c0cd1dfddbbce507fd3b043061b9b00ad6def49d7285453c753f09409`).
