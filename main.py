#!/usr/bin/env python3
"""Entry: Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (gate: UTF-8, 1-1000 chars).
No network, no external dependencies, stdlib only.
"""

import os

ENTRY = """RAIN LANTERN FORMULA — same character, sound & look in every scene.
TEMPLATE: [CHAR SHEET]+[ACTION]+[PLACE], Pixar 3D, warm light, 9:16, 24fps, seed 4721, motion 0.5x. Paste the sheet verbatim.
CHARACTER LOCK: Milo = small orange tabby, big green eyes, blue knitted scarf. Seed 4721 fixed. Same ref milo_ref.png every prompt. Regen on drift.
SOUND LOCK: one voice/character: Milo = warm soft meow (milo_v1). SFX: soft rain loop. Music: gentle piano 72 BPM, same track. Mix: voice -6dB, rain -18dB, piano -24dB.
QUALITY LOCK: 1080x1920, 24fps, one style (Pixar 3D), no fast cuts. Negative: no extra limbs, no drift, no flicker.
WORKFLOW: 1 sheet+ref 2 lock seed 3 gen scene 4 check vs ref 5 last frame of N = first frame of N+1 6 sound pass 7 export. TOOLS: image gen, video gen (Kling/Runway/Pika), ElevenLabs, Resolve.
SCENES — Milo & the Rain Lantern: S1 walks in rain, lantern unlit. S2 lantern lights warm gold, rain turns to sparkles. S3 shares light with friends under one umbrella."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
