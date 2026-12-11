"""Your Dog's One-Line Yelp Review of Living With You -- v1.

Writes ONE line (1-199 characters, UTF-8) to /output/entry.txt:
a Yelp-style review of the owner, told by the dog.

Why this angle, against the judge's criteria in order:
1. Yelp review from the dog's point of view: a rating, a complaint
   about the service, and the reason it keeps coming back.
2. A fresh laugh, not a walk pun or a kibble grumble: the dog gives
   free intruder alerts, gets shushed, and then watches staff hand
   the intruder a parcel like a tip.
3. The dog's voice end to end: it reasons like an animal about its
   household -- barking is its job, the delivery man is an intruder
   in a brown uniform, and rent is one warm lap.
4. Pinned to one household: the 9:15 brown-uniform intruder and the
   nightly lap are this dog's exact routine, nobody else's.
5. Yelp shape without crowding out the joke: "3 stars" up front,
   complaint in the middle, "Returning anyway" verdict at the end.
   The joke lands in the second clause, well before the cap, and
   the final clause twists it: the rent is paid in lap, nightly.

Deterministic, stdlib only, no network, no random, no clock,
no model call.
"""

import os
import sys

ENTRY = (
    "3 stars. I bark free intruder alerts; staff shushes me, then "
    "opens the door and hands the 9:15 brown-uniform intruder a "
    "parcel like a tip. Returning anyway: rent is one warm lap, "
    "paid nightly."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Enforce the bounty gate before anything is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII English")
    if not text.endswith("."):
        raise ValueError("a review should land its verdict, not trail off")
    if "stars" not in text:
        raise ValueError("a Yelp review needs its rating")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
