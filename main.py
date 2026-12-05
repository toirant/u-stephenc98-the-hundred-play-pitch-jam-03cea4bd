#!/usr/bin/env python3
"""Echo Cartographer - The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). The pitch is embedded in this
file and written deterministically: the same bytes on every run, with
no network, no clock and no randomness.

The pitch follows the brief's four lines exactly:
  1. Name
  2. Hook - one sentence on why it is fun
  3. Core loop - what the player does in the first 30 seconds
  4. Why replay - what makes every run different and pulls you back

Gate: the text is at most 800 characters and at most 120 words.
"""

import os

# The pitch, one list item per line, in the brief's order.
PITCH_LINES = [
    "Name: Echo Cartographer",
    "Hook: You map a living cave by clapping \u2014 every sound paints the walls, and every sound wakes something.",
    "Core loop: In your first thirty seconds you clap once, watch the map bloom around you in ripples, then freeze as a distant shape turns toward the noise and starts moving.",
    "Why replay: The cave rearranges itself every run \u2014 new chambers, new creatures drawn to different sounds \u2014 so no map is ever finished and every clap is a gamble.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def build_pitch() -> str:
    """Join the four pitch lines into the entry text."""
    return "\n".join(PITCH_LINES) + "\n"


def check_pitch(text: str) -> None:
    """Fail loudly if the pitch ever breaks the bounty gate.

    The gate the sealed scorer enforces: 1 to 800 characters of UTF-8
    text, not only white space. The brief adds at most 120 words and
    exactly four lines, so check all three here before writing.
    """
    lines = [line for line in text.split("\n") if line.strip()]
    if len(lines) != 4:
        raise SystemExit(f"pitch must be exactly 4 lines, got {len(lines)}")
    if not text.strip():
        raise SystemExit("pitch must not be only white space")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"pitch is {len(text)} chars, over the {MAX_CHARS} cap")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"pitch is {len(words)} words, over the {MAX_WORDS} cap")


def main() -> None:
    text = build_pitch()
    check_pitch(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words, 4 lines")


if __name__ == "__main__":
    main()
