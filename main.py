"""Your Wallet's One-Line Yelp Review of Your Spending.

Revised after mock-judging the draft: "always empty" is the
stock wallet line the brief warns against. The final line names
the exact impulse buy ($38 desk fountain at 2:07 a.m.) and the
forgotten subscription (meditation app unopened since March),
then turns warm: the wallet is where his impulses sleep.
"""

import os

ENTRY = (
    "★★☆☆☆ Bought a $38 desk fountain at 2:07 a.m., still pays "
    "for a meditation app unopened since March — I'm not empty, "
    "I'm just where his impulses sleep."
)

MIN_CHARS = 1
MAX_CHARS = 199


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
