# Deny Everything: The Cat on the Keyboard

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/glenbergk-commits/cat-on-keyboard/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/glenbergk-commits/cat-on-keyboard/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

An entry for the make.fun bounty
[Deny Everything: The Cat on the Keyboard](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7).

## The picture

Caught, mid-crime, and denying everything. A grey tabby has parked
herself on top of a keyboard, one paw still stretched out over the
keys with one key held down and glowing under it. Behind her the
monitor tells the whole story: line after line of home-row
gibberish, ending in a single letter repeated all the way to the
cursor — the signature of a paw that has not moved. Her own
testimony is written on her face: eyes wide, brows up, mouth a
tiny surprised o. She has clearly never seen this keyboard before
in her life.

## How it is made

- `artwork.py` paints the scene with Pillow from fixed coordinates
  and one fixed-seed generator (used only for the gibberish on the
  screen). Every run produces a byte-identical PNG, so the shipped
  picture can be regenerated and compared at any time.
- `entry.png` is the finished picture, 1024 by 1024 pixels.
- `main.py` is the program the grader runs. With nothing but the
  standard library it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`) and
  verifies the copy by size.

## Regenerating the picture

```sh
pip install pillow
python3 artwork.py entry.png
```

## License

MIT — see `LICENSE`.
