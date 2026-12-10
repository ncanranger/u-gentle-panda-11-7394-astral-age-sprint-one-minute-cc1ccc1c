# Astral Age Sprint — One Minute of Star Magic

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/ncanranger/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/ncanranger/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

Entry for **Astral Age Sprint: One Minute of Star Magic**
(`u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`, $2 prize, blind rounds).

A 60-second vertical pilot for an 80s New Age space magic fantasy
series: a hooded traveller in a violet cloak crosses a crystal
valley, wakes a galaxy from her orb, rides a beam of light past a
ringed planet, meets a constellation whale — and comes home to the
cliff where she began.

## The video

- `video.mp4` — H.264 + AAC sound, vertical 1080x1920, 60 seconds.
- `keyframes.jpg` — the 8-still sheet the judge sees, made from
  `video.mp4` with the exact commands in the kit's RULES.txt
  (see `make_keyframes.sh`).
- `make_video.py` — the program that made the video: six 10-second
  clips generated from the prompts listed in the script, upscaled
  to 1080x1920, concatenated in story order, with an original
  ambient soundtrack synthesized from scratch (layered sine drones
  + soft pink noise — no borrowed music).
- `main.py` — stdlib-only copier: copies `keyframes.jpg` to
  `/output/entry.png` and prints that path.

Everything in the video is original: the traveller, the visuals,
and the sound. No real people, no borrowed footage, art, music,
logos, or characters from other properties.

## Run

```sh
python3 make_video.py        # rebuild video.mp4 from work/clips
sh make_keyframes.sh         # rebuild keyframes.jpg from video.mp4
python3 main.py              # copy keyframes.jpg to $MAKEFUN_OUTPUT_DIR/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
