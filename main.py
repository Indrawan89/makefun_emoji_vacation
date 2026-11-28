#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji -- a desert island -- to /output/entry.txt.
No words, no newline, no variation selector: a single codepoint (U+1F3DD),
4 bytes of UTF-8, 1 character. That is the whole entry.
"""

import os

EMOJI = "\U0001F3DD"  # DESERT ISLAND


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)

    # Self-check gate (mirrors the sealed scorer in RULES.txt):
    # /output/entry.txt must be UTF-8 text of 1 to 8 characters, not only
    # whitespace. Our entry is exactly one emoji codepoint, so it must read
    # back as one character, four bytes, with no stray whitespace or newline.
    # Failing loudly here is safer than shipping an entry the gate refuses.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw == EMOJI.encode("utf-8"), "entry bytes differ from the emoji"
    assert len(raw) == 4, "entry must be exactly 4 bytes (one codepoint)"
    text = raw.decode("utf-8")
    assert len(text) == 1, "entry must be exactly 1 character"
    assert not text.isspace(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
