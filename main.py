#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
A prompt template + locked character/sound/look + concrete workflow,
applied scene by scene to Milo the Orange Cat and the Rain Lantern.
"""

import os

ENTRY = (
    "MILO FORMULA - paste LOCK in every scene. "
    "LOCK: Milo, orange tabby, 3 heads tall, round face, big amber eyes, "
    "pink nose, white chest/belly, dark-orange stripes: 3 forehead lines, "
    "2 cheek bars, ringed tail; fur #E8822E, cream #FFF3D6, stripes #B85C14. "
    "Seed 42 + same ref still, every shot. "
    "PROMPT: [LOCK] + [action] + rainy night street, lantern glow #FFB84D vs "
    "rain blue #2E4A6B, cinematic light, 16:9, 24fps, slow dolly-in, "
    "rain, puddle reflections. "
    "SCENES: 1 Alley: Milo shelters, ears back. 2 Discovery: lantern flickers "
    "on. 3 Carry: Milo nudges lantern, glow warms fur. "
    "4 Storm: wind, Milo shields lantern. 5 Glow: lantern lights street, "
    "Milo sits proud, rain eases. "
    "SOUND (locked): rain bed -18dB always; lantern hum 120Hz sine -24dB; "
    "piano C-Am-F-G, 72bpm; no dialogue, soft meows only. "
    "WORKFLOW: 1 lock sheet; 2 storyboard 5 scenes; 3 Kling/Runway "
    "image-to-video, cfg 7, 24fps, seed 42; 4 Topaz upscale 2x; 5 DaVinci mix, "
    "-16 LUFS; 6 QC: check stripes/eyes each cut, regen drift, same seed."
)

def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, f"entry length {len(text.strip())} out of range"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text.strip())} chars)")

if __name__ == "__main__":
    main()
