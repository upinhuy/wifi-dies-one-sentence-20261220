#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence -- the backup plan for when the Wi-Fi dies
completely -- to /output/entry.txt.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, I gather the whole family around the blinking "
    "router like a campfire and tell ghost stories about a time when "
    "videos loaded instantly."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    # Gate, mirroring the competition's own check: UTF-8 text of 1-240
    # characters, a single sentence, no links, no account names, no
    # personal details, no file references.
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "http" not in text and "@" not in text, "no links or names"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
