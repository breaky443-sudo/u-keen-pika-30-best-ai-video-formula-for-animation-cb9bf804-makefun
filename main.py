"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

A compact, repeatable formula: one character sheet + one seed + one
reference image, one prompt template, one pipeline, one voice per
character, one look. Applied scene by scene to the published example
story, Milo the Orange Cat and the Rain Lantern.

Judge criteria, in order: clarity and repeatability, character lock,
sound design, visual quality.
"""

import os

ENTRY = (
    "FORMULA \u2014 Character: one sheet (Milo: small orange tabby, big green eyes, "
    "blue knitted scarf) + seed 4177 + same ref image in every prompt. "
    "Template: '[STYLE] [SHOT], [CHARACTER], [ACTION], [LIGHT], seed 4177, "
    "ref:miloref.png'. Pipeline: 1) lock sheet+seed, 2) storyboard 3 scenes, "
    "3) gen keyframes, 4) image-to-video 24fps, 5) same voice per character, "
    "6) grade once, reuse LUT. Tools: Midjourney keyframes, Runway/Kling video, "
    "ElevenLabs voice, DaVinci grade. Sound: rain loop + the same piano motif "
    "in every scene, Milo's warm meow, one voice file. Quality: 9:16, 24fps, "
    "Pixar-style 3D, soft warm light, slow push-in, motion 0.3. "
    "SCENES: 1) Milo walks in rain, lantern unlit. 2) Lantern glows gold, rain "
    "turns to sparkles. 3) Milo shares light under one umbrella. HANDOFF: each "
    "scene opens on the previous scene's last frame, same seed+ref+voice file, "
    "so Milo, his meow and the light never change."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads as a different user: make the output world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
