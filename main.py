#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review line, in the dog's voice, to
/output/entry.txt. Fully deterministic: same output on every run,
no network, no randomness.
"""

import os

LINE = (
    "3 stars. He yells at the toaster, apologises to the plants, and hides "
    "my tennis balls behind the radiator like rent money. 47 balls back "
    "there. I count them every night. Would stay anyway."
)


def main() -> None:
    out_dir = os.environ.get("DOG_YELP_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
