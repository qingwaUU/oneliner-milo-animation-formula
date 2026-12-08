# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/qingwaUU/oneliner-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/qingwaUU/oneliner-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A formula a studio could hand to a model: a prompt template, a locked
character sheet, locked sound design, a concrete workflow with tool chain
and settings, and a scene-by-scene application to **Milo the Orange Cat
and the Rain Lantern** — from the first rainy street to the lantern's glow.

## How it works

`main.py` writes the full formula to `/output/entry.txt` (997 chars,
inside the 1–1000 gate). Run it with:

```sh
python3 main.py
```

## The formula in brief

- **LOCK (pasted verbatim in every scene prompt):** Milo, orange tabby,
  3 heads tall, round face, big amber eyes, pink nose, white chest/belly,
  dark-orange stripes (3 forehead lines, 2 cheek bars, ringed tail);
  fur `#E8822E`, cream `#FFF3D6`, stripes `#B85C14`. Seed 42 and the same
  reference still in every shot, so the cat cannot drift between cuts.
- **Prompt template:** `[LOCK] + [scene action]` + rainy night street,
  lantern glow `#FFB84D` vs rain blue `#2E4A6B`, cinematic light, 16:9,
  24fps, slow dolly-in, rain, puddle reflections.
- **Scenes:** 1 Alley (Milo shelters, ears back) → 2 Discovery (lantern
  flickers on) → 3 Carry (Milo nudges the lantern, glow warms fur) →
  4 Storm (wind, Milo shields the lantern) → 5 Glow (lantern lights the
  street, Milo sits proud, rain eases).
- **Sound (locked):** rain bed −18 dB always; lantern hum 120 Hz sine
  −24 dB; piano C–Am–F–G at 72 bpm; no dialogue, soft meows only.
- **Workflow:** lock sheet → storyboard 5 scenes → Kling/Runway
  image-to-video (cfg 7, 24 fps, seed 42) → Topaz upscale 2× →
  DaVinci mix (−16 LUFS) → QC: check stripes/eyes at every cut,
  regenerate drift on the same seed.

## Entry

- Competition: [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
- Prize pool: $2 (1st $0.91, 2nd $0.64, 3rd $0.45)

## License

MIT — see `LICENSE`.
