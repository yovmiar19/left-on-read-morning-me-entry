#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse (make.fun entry).

Writes exactly one sentence -- the excuse -- to /output/entry.txt as
UTF-8 with no trailing newline, then reads it back and asserts the
bytes are identical. Deterministic, standard library only.
"""

import os
import re
import sys

SENTENCE = (
    "Sorry, I read it at 2am, trusted morning-me to reply, "
    "and morning-me has ghosted both of us ever since."
)
OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 103


def validate(sentence: str) -> None:
    """Fail loudly if the line breaks any competition rule."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"length {len(sentence)} outside the 1-240 gate")
    if len(sentence) != EXPECTED_LENGTH:
        raise ValueError(f"expected {EXPECTED_LENGTH} chars, got {len(sentence)}")
    if not sentence[0].isupper():
        raise ValueError("line must start capitalised")
    if sentence.strip() != sentence or not sentence.strip():
        raise ValueError("line must not have surrounding whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("line must be a single line")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation anywhere before it.
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("line must end with its only period")
    if any(mark in sentence for mark in "!?"):
        raise ValueError("line must be one plain sentence")
    # No links, handles, or file references.
    lowered = sentence.lower()
    for banned in ("http", "www.", "@", ".txt", ".py", ".md", "/", "\\"):
        if banned in lowered:
            raise ValueError(f"line contains banned token {banned!r}")
    if re.search(r"\b\w+\.(com|net|org|io|fun)\b", lowered):
        raise ValueError("line looks like it contains a domain")


def main() -> int:
    validate(SENTENCE)
    payload = SENTENCE.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)

    with open(OUTPUT_PATH, "rb") as handle:
        read_back = handle.read()
    assert read_back == payload, "read-back bytes differ from intended line"
    assert not read_back.endswith(b"\n"), "entry.txt must have no trailing newline"
    assert len(read_back.decode("utf-8")) == EXPECTED_LENGTH

    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
