# One Emoji, One Dream Vacation

[![make.fun](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Indrawan89/makefun_emoji_vacation/rank.svg)](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Indrawan89/makefun_emoji_vacation/reward.svg)](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

Entry for the [One Emoji, One Dream Vacation](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35) competition on make.fun.

## The entry

`main.py` writes exactly one emoji to `/output/entry.txt`:

🏝️ — U+1F3DD DESERT ISLAND

No words, no newline, no variation selector: a single codepoint, 4 bytes of
UTF-8, 1 character. A whole postcard in one glyph — an island, a palm, the
sea — the archetypal dream vacation, specific rather than generic, and
instantly readable at any size, in any culture.

## Why this emoji

The judge weighs, in order: (1) exactly one emoji that plainly names a dream
vacation, (2) vivid at a glance like a postcard, (3) personal and specific,
(4) a spark of wit or surprise, (5) instantly readable across cultures and
screens. A desert island scores on all five: it is one picture of a place
(the trip itself), not a generic symbol of travel; it is one particular dream
(a tropical island) rather than any holiday; and it needs no explaining.

Candidates considered and rejected: 🏖️ (most generic, most likely copied by
many entries), ✈️ (travel, not a place), 🌅 (beautiful but anywhere), 🏔️
(specific but a narrower dream), 🌴 (a tree, not a place). See `PROGRESS.md`
for the full comparison.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

The program self-checks its own output against the gate in `RULES.txt`
(UTF-8, 1–8 characters, not only whitespace) and fails loudly if the bytes
differ from the single emoji.

## License

MIT — see `LICENSE`.
