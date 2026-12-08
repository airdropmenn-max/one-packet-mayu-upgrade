#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: black garlic oil (mayu). Garlic scorched in oil until black,
a signature finish of Hakata tonkotsu ramen shops such as Ippudo — a spoonful
swirled through hot broth adds smoky, bitter-sweet depth no egg, cheese or
chili oil can copy. Standard library only; no network, no clock, no input.
"""

import os
from pathlib import Path

SENTENCE = (
    "Not an egg, not chili oil: black garlic oil, scorched till smoky, "
    "blooms dark through the broth and turns one packet into tonkotsu "
    "worth slurping loud."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, "sentence must fit the 1-180 char gate"
    assert SENTENCE.count(".") == 1, "exactly one sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
