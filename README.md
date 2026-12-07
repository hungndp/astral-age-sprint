# Astral Age Sprint: One Minute of Star Magic

[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/hungndp/astral-age-sprint/rank.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/hungndp/astral-age-sprint/reward.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space magic fantasy series,
made for the make.fun competition
[Astral Age Sprint: One Minute of Star Magic](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

## The story

Lyra, a young stargazer with long silver-lilac hair and a flowing
iridescent robe, reads a glowing constellation map in her rooftop
observatory, wakes a pulsing star-orb, and opens a neon portal in the
sky. She climbs a floating astral temple, rides a gentle cosmic
star-whale through the nebula, and reaches the Star Heart — then dawn
breaks over the city and the constellations fade. Eight scenes, one
continuous arc, all original: no real people, no borrowed characters,
logos, art or music.

## Files

- `video.mp4` — the pilot: 56.5 s, 1080x1920, 30 fps, H.264 + AAC.
- `build_video.py` — the program that made the video: it pans each of
  the 8 generated stills in `assets/` (slow Ken Burns drift + 0.5 s
  crossfades) and synthesizes an original ambient soundtrack with
  ffmpeg sine sources only (A major-add9 pad, shimmer chimes, echo).
  Run `python3 build_video.py` to reproduce `video.mp4` from `assets/`.
- `keyframes.jpg` — the 8-still sheet the judge sees, made from
  `video.mp4` with the exact commands in the kit's `RULES.txt`
  (1004x886, under 1 MiB).
- `main.py` — the entrypoint (stdlib only): copies `keyframes.jpg` to
  `/output/entry.png` and prints that path.

## Scenes

1. Opening — lone stargazer on a neon rooftop under a huge aurora sky
2. The glowing crystal constellation map
3. Lyra holding the pulsing star-orb
4. A neon portal opening in the sky
5. The floating astral temple among the stars
6. The gentle cosmic star-whale swimming through the nebula
7. Lyra reaching the Star Heart
8. Closing — dawn over the city, the constellation fading

## License

MIT — see [LICENSE](LICENSE).
