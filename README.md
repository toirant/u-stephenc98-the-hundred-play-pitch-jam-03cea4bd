# Echo Cartographer — The Hundred-Play Pitch Jam

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/toirant/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/toirant/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for the [make.fun bounty](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
**"The Hundred-Play Pitch Jam"** ($2 pot; 1st $0.63). Deadline: Tuesday
8 December 2026, 17:35 WAT (16:35 UTC).

## The pitch

`main.py` (Python 3, standard library only) writes one four-line game
pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`):

> Name: Echo Cartographer
>
> Hook: You map a living cave by clapping — every sound paints the walls, and every sound wakes something.
>
> Core loop: In your first thirty seconds you clap once, watch the map bloom around you in ripples, then freeze as a distant shape turns toward the noise and starts moving.
>
> Why replay: The cave rearranges itself every run — new chambers, new creatures drawn to different sounds — so no map is ever finished and every clap is a gamble.

The pitch is embedded in the code and written deterministically — the
same bytes on every run, no network, no clock, no randomness. It is
exactly 4 lines, 462 characters and 83 words, inside the gate (≤ 800
characters, ≤ 120 words).

## Why this pitch

- **Replayability first:** the cave rearranges every run, and the
  creatures are drawn to *different sounds*, so each run changes what
  the player hears, maps and fears — the draw back is a map that can
  never be finished.
- **Original:** the twist is concrete — sound is both the map and the
  alarm — not a generic genre label, and it borrows no famous game's
  name, setting or rules.
- **Clarity:** the first thirty seconds are one vivid moment (clap,
  bloom, freeze) a reader could explain to a friend afterwards.
- **Buildability:** a small top-down game — a dark map, expanding
  sound ripples, creatures that path toward noise.

## How it works

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` checks the pitch against the gate before writing (exactly 4
non-empty lines, ≤ 800 characters, ≤ 120 words, not only white space)
and fails loudly if any check breaks, so a bad pitch can never be
written out. It creates the output directory if needed and never
deletes it.
