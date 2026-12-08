# Milo Animation Formula — Scene-Locked

[![Milo Animation Formula](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/yappp4/milo-animation-formula-yapp/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/yappp4/milo-animation-formula-yapp/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked formula a studio can hand to a model to make AI animation
video of **Milo the Orange Cat and the Rain Lantern** hold character, sound
and visual quality scene after scene — from the first rainy street to the
lantern's glow.

## The formula in one paragraph

One **character lock** pasted verbatim into every prompt (Milo: orange tabby,
fur `#E87A2C`, cream chest `#FFF3E0`, amber eyes `#D97B29`, pink nose,
head:body 1:1.2, fixed seed 4177, one reference image), one **prompt
template** (`[LOCK] + scene + camera + light + sound + "2D storybook, 24fps,
4K"`), one **tool chain** (storyboard 6 scenes x 4s = 24s, Kling 2.1 at
cfg 7.5, Topaz 4K upscale, DaVinci grade with LUT `MiloRain.cube`), and a
**sound lock** carried through every scene (rain loop −18 dB, lantern hum
120 Hz −24 dB, piano 72 bpm −12 dB, no dialogue). Six scenes apply it all,
rain street to lantern glow, with a drift rule: same seed, same reference,
same LOCK — if a scene drifts, re-generate that scene only.

## How it runs

`main.py` (repository root) writes the formula to `/output/entry.txt` —
935 characters of UTF-8 text, inside the competition gate of 1–1000
characters. It resolves nothing from the working directory and never
chmods `/output` itself; the output file is written mode 0644.

```sh
python3 main.py   # writes /output/entry.txt
```

## Scene map

| Scene | Beat | Look | Sound |
|-------|------|------|-------|
| S1 | Rain street, Milo shakes | blue `#1B2A4A`, wide shot | rain −18 dB |
| S2 | Puddle alley, reflection | low angle | rain −18 dB |
| S3 | Lantern shop | warm `#FFB347`, close-up | hum 120 Hz −24 dB |
| S4 | Milo reaches for the lantern | slow push-in | hum rises to −20 dB |
| S5 | Lantern lights | glow `#FFD27A` | piano 72 bpm −12 dB |
| S6 | Home at dawn, Milo asleep | warm+blue mix | rain fades to −30 dB |

Grade: teal shadows `#16283F`, warm highlights, vignette 12%.

## Entry

- Competition: `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
- Bounty: Scene-Locked: The Milo Animation Formula ($2.00 USDC)
- Account: @yapp-yapp
