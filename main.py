#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan (make.fun).

Writes exactly one funny sentence (1-240 characters) to
/output/entry.txt, per the bounty gate: a plan for when the
Wi-Fi dies completely, with no links, account names, personal
details or file references.

The angle avoids the saturated field vehicles (router reboots,
router funerals and candlelit vigils, fridge raids, houseplants,
cats, family group chats, buffering/loading/refreshing, manuals
and passwords, hotspots, carrier pigeons, medieval throwbacks,
neighbours and board games) and uses a grounded, nearly
untouched one instead: ringing your own doorbell and playing
both host and visitor. One concrete number (a polite 30
seconds), an escalating list of good manners that reads cleanly
aloud, and the twist in the final clause: offline customer
service ends by asking yourself for a five-star review.

Deterministic: no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "When the Wi-Fi dies, I ring my own doorbell, wait a polite "
    "30 seconds in the hall, answer in a clean shirt, apologise "
    "to myself for the delay, offer myself a biscuit on a tray, "
    "and ask myself for a five-star review."
)


def validate(entry: str) -> None:
    """Check the entry against the published gate before writing.

    Gate: UTF-8 text of 1-240 characters, not only white space.
    Judge brief: one sentence stating a plan for when the Wi-Fi
    dies, a specific surprising idea instead of a bored shrug,
    no links, account names, personal details or file
    references, crisp wording with no filler, and a line a
    listener would repeat to a friend. The entry above is 215
    characters: nearly the full budget without padding, one
    concrete wait (30 seconds), a doorbell scene nobody else
    in the field is using, and the five-star twist last.
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 240, f"entry is {len(entry)} chars, gate is 1-240"
    # One sentence: a single terminal full stop, at the very end.
    assert entry.endswith(".") and entry.count(".") == 1, "one sentence only"
    assert "http" not in entry and "@" not in entry, "no links or account names"
    # No trailing newline is written, so the file itself stays
    # inside the 240-character gate even if the scorer counts
    # every character in the file, newline included.
    assert entry == entry.strip(), "entry must not pad with white space"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
