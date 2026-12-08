#!/usr/bin/env python3
"""Milo Animation Formula — Scene-Locked entry writer.

Writes the formula to /output/entry.txt (program/v1). The formula text is
embedded below; no file is resolved from the working directory, so the
program runs the same with cwd / and the repo at /bot.
"""
import os
import stat

ENTRY = """MILO FORMULA — SCENE-LOCKED
LOCK (verbatim in every prompt): Milo, orange tabby kitten, fur #E87A2C, cream chest #FFF3E0, amber eyes #D97B29, pink nose, head:body 1:1.2, seed 4177, ref milo.png. Append action only.
TEMPLATE: [LOCK] + scene + "35mm f/2.8, dolly-in 0.5m/s" + light + sound + "2D storybook, 24fps, 4K".
CHAIN: storyboard 6x4s=24s > Kling 2.1 cfg 7.5 seed 4177 > Topaz 4K > DaVinci LUT MiloRain.cube > mix.
S1 Rain street: blue #1B2A4A, rain -18dB, wide shot, Milo shakes.
S2 Puddle alley: reflection, low angle, rain -18dB.
S3 Lantern shop: warm #FFB347, hum 120Hz -24dB, close-up.
"""

ENTRY += """S4 Milo reaches: paw out, slow push-in, hum rises to -20dB.
S5 Lantern lights: glow #FFD27A, piano 72bpm -12dB.
S6 Home at dawn: warm+blue mix, rain fades to -30dB, Milo asleep by lantern.
GRADE: teal shadows #16283F, warm highlights, vignette 12%. No dialogue. CHECK: same seed, same ref, same LOCK every scene — drift: re-gen that scene."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
