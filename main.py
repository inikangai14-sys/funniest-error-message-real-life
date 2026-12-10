#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The entry (72 characters, 14 words, one sentence):
    Error 404: Wake-up call not found — your alarm went off, but you didn't.

Why it works:
- The problem is instantly recognisable to everyone: the alarm rang and
  you slept straight through it.
- The code feeds the joke: HTTP 404 "not found" — the wake-up call itself
  is the missing resource.
- The punchline is a reversal that shows the failure instead of stating
  it: the alarm "went off", but you didn't. "Went off" pulls double duty
  (the alarm sounded / you failed to get up), and "wake-up call" does too
  (the call to wake you / a hotel wake-up call).
- The funniest words sit at the very end, earning the read, and the humour
  pokes at the situation, not at any person.

Standard library only; deterministic — no network, no clock, no randomness.
Running it twice produces byte-identical output.
"""

import os
import sys

ENTRY = "Error 404: Wake-up call not found \u2014 your alarm went off, but you didn't."

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    text = ENTRY
    encoded = text.encode("utf-8")

    # Sealed gate, self-checked: UTF-8, 1-180 characters, not only
    # whitespace, one sentence, at most 25 words.
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"gate failed: {len(text)} characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: only whitespace", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print("gate failed: too many words", file=sys.stderr)
        return 1
    if sum(text.count(c) for c in ".!?") != 1 or not text.rstrip().endswith("."):
        print("gate failed: not exactly one sentence", file=sys.stderr)
        return 1
    if text != text.rstrip():
        print("gate failed: trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)

    # Read back and verify the bytes.
    with open(path, "rb") as f:
        if f.read() != encoded:
            print("verify failed: bytes differ", file=sys.stderr)
            return 1

    print(f"wrote {path}: {len(text)} characters, {len(text.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
