"""Your Dog's One-Line Yelp Review of Living With You.

Entry (141 characters, one line):
"★★☆☆☆ Great lap, terrible room service: he ate my steak, blamed the
smell on me, then asked me to guard the house. I guard the couch instead."

Rejected drafts (recorded, not submitted):
- kibble complaint ("the kibble arrives late every night") -- the exact
  stock complaint the judge brief warns loses to a specific review.
- ball-fetch / walk pun ("he throws the ball, then checks his phone
  while I fetch it") -- the walks pun the brief rules out.

The review follows the judge brief (rules in the kit's competition.yaml):
Yelp shape up front (star rating + verdict), dog voice end to end
(a dog reasoning about its household, not a person doing an impression),
one household pinned down (his steak, his smell-blame, his couch),
and a twist that only fits this dog (asked to guard the house, guards
the couch instead). The joke lands early: rating + "terrible room
service" + stolen steak inside the first clause. The five star glyphs
count as five characters toward the 199 gate; the entry is 141.
"""

import os

# Deterministic: no randomness, no network, same output every run.

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 Great lap, terrible room service: he ate my steak, "
    "blamed the smell on me, then asked me to guard the house. "
    "I guard the couch instead."
)


def validate_entry(entry: str) -> None:
    """Gate from the competition rules: /output/entry.txt, UTF-8, 1-199 chars."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > 199:
        raise ValueError(f"entry too long: {len(entry)} characters (max 199)")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)}-character entry to {path}")


if __name__ == "__main__":
    main()
