"""Write the Lantern-Loop AI animation formula to /output/entry.txt.

Stdlib only, no network, deterministic: the same text on every run.
The text must stay inside the gate (1-1000 UTF-8 chars, not blank).
"""

import os

ENTRY = """THE LANTERN-LOOP FORMULA — one cat, one sound, one look, repeatable.

TEMPLATE: [LOCKED CHAR] does [ONE ACTION] in [PLACE], [LIGHT], [STYLE], [CAMERA] — same order every scene.

CHARACTER LOCK: Milo — small orange tabby, big green eyes, blue knitted scarf. One sheet, seed 4721, same reference image in every scene; reject drifted frames.

SOUND LOCK: Milo: one warm meow voice. Sound bed: one soft rain loop under one gentle piano motif, mixed once at -14 LUFS and reused.

QUALITY LOCK: 9:16, 24fps, Pixar-style 3D, soft warm light. One style tag, seed 4721; slow push-in only, 2s holds, no whip pans; drifted shots regenerated on the same seed.

WORKFLOW: 1 lock sheet + seed; 2 write prompts; 3 generate; 4 check locks; 5 mix sound; 6 carry last frame + reference to the next scene.

TOOLS: seed-locked image-to-video gen, DAW, frame checker.

SCENES: 1 Milo walks in rain, lantern unlit. 2 Lantern glows warm gold, rain turns to sparkles. 3 Milo shares the light with friends under one umbrella."""

OUT = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {OUT} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
