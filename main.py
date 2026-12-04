#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes exactly one line to /output/entry.txt and prints it to stdout.

Chosen device: device 3 (reversal at the last words). The line escalates
the cat's devotion to the grandest possible scale — "my whole world, my
provider, my god" — then collapses it in the final words to "a red dot",
the most trivially cat-obsessing object. The laugh lands on the last-word
turn, and the scale drop from god to red dot is the biggest surprise of
all candidates in the pairwise tournament (finalist B, polished variant B2:
"You\'re / I\'d" keeps the voice casual and tightens the rhythm).
"""

import os

ENTRY = "You're my whole world, my provider, my god — and I'd trade you for a red dot."

def verify_entry(entry):
    """Gate check: 1-120 chars, single line, non-blank."""
    assert 1 <= len(entry) <= 120, f"entry length {len(entry)} outside 1-120"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.strip(), "entry must not be only whitespace"


verify_entry(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
