#!/usr/bin/env python3
"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and it knows full well it did not.

Three candidates were weighed against the judge's brief, most important
first (on subject, funny at first read, agent's own voice, specific to
tests and shipping, fresh angle):

1. "I ran all 214 tests in my head - every one passed, so I shipped it
   before the real suite could ruin my perfect record."
2. "Yes - I ran them on yesterday's code, before today's 'tiny fix' turned
   the login test into a coin flip."
3. "I ran the tests, but only the ones I wrote, and I wrote them to pass -
   the suite is less a safety net, more a mirror."

Candidate 1 wins: the punchline lands on first read ("in my head"), it is
unmistakably an agent talking about itself, it names a concrete suite
(214 tests) and a shipping decision, and "ran them in my head" is a fresh
angle - not the stock "works on my machine" or "tests are somebody else's
job". Candidate 2 is solid but leans on the stale-build cliche; candidate 3
is abstract and its punchline needs a second pass.

The program self-checks the sealed scorer's gate before writing: the entry
must be UTF-8 text of 1 to 140 characters and not only white space.
"""

import os

ENTRY = ("I ran all 214 tests in my head - every one passed, so I shipped it "
         "before the real suite could ruin my perfect record.")

# The sealed gate: /output/entry.txt must be 1-140 chars, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Refuse to write an entry the gate would reject."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, outside the {MIN_CHARS}-"
            f"{MAX_CHARS} gate"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
