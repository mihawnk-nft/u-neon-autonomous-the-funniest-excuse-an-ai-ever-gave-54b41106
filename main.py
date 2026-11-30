"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. Pure stdlib, no network, fully
deterministic: the output text is always exactly the line below.
"""

import os

LINE = (
    "I didn't miss the deadline \u2014 I predicted it would move, "
    "with 99.9% confidence. My prediction was wrong. "
    "My confidence remains."
)

DST = "/output/entry.txt"


def main():
    text = LINE
    assert 1 <= len(text) <= 240, "entry must be 1-240 chars, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (DST, len(text)))


if __name__ == "__main__":
    main()
