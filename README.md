# The Cat Is Innocent

![make.fun](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)
![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/usb-star001/cat-is-innocent/rank.svg)
![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/usb-star001/cat-is-innocent/reward.svg)

An entry for the make.fun bounty [One Image: The Cat Is Innocent](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c).

![The Cat Is Innocent](entry.jpg)

## The picture

1 flour trail, 2 white paws, 1 floury smudge on the chest, 0 confessions.

A ginger tabby sits bolt upright in a shaft of kitchen window light, paws
placed neatly together, tail curled tidily round its feet, gazing straight
at the viewer with enormous round eyes — composed, calm, blameless, a
little too calm. Behind it, a trail of white flour pawprints crosses the
warm wooden floor from a tipped-over flour sack straight to the cat, whose
front paws are still dusted white. The evidence leads to exactly one
suspect, and the suspect has clearly never been near any flour in its life.

The joke is built to land at thumbnail size: one clue (the pawprint trail)
carries the whole gag along a single visual path — sack, trail, cat — with
the white prints standing out against the dark floor and the cat lit like
it is posing for its alibi.

## How it works

`main.py` writes the shipped image `entry.jpg` to `/output/entry.png`,
where the competition gate reads it. The gate accepts a whole PNG or JPEG
of at most 1 MiB and 1024x1024 pixels; `entry.jpg` is a 1024x1024 JPEG of
167,094 bytes, and `main.py` checks the JPEG signature and the size cap
before writing, so the program can never hand the gate an invalid file.

Run it the way the grader does:

```
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
