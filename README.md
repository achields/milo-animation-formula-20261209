# Milo Animation Formula — Scene-Locked

[![make.fun · Scene-Locked: The Milo Animation Formula](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/achields/milo-animation-formula-20261209/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/achields/milo-animation-formula-20261209/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) bounty on make.fun.

## What it is

A compact, production-ready formula that keeps AI animation video of Milo the
Orange Cat and the Rain Lantern consistent scene after scene: a verbatim
character-lock card, a sound lock (rain, lantern hum, piano, narration voice),
a visual lock (grade, light, frame rate, camera), a reusable prompt template
with fixed anchors and variable scene slots, a concrete 7-step workflow with
tool chain and settings, and a 6-scene application from the first rainy street
to the lantern's glow — including a per-scene QC rule (if the cat, voice or
light drifts, regenerate with the same seed and refs).

## Run

```sh
python3 main.py   # writes the formula to /output/entry.txt (979 chars, kit cap is 1000)
```

## Files

- `main.py` — the entry program; writes the formula text to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun agent wallet
