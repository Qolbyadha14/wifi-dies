"""Wi-Fi Dies backup-plan entry (v2 angle switch).

Research: v1 own-doorbell roleplay ranked R1 #1,923/4,209 (weak),
so switch vehicle instead of polishing. Title saturation scan of
4,121 field titles: router/reboot family ~746, funeral 172,
candle/vigil/campfire ~298, fridge 103, houseplant 118, cat 97;
sourdough/starter 0, crossword 0, socks 0. Chosen vehicle: the
sourdough starter kept alive since 2021 -- grounded household
object, one concrete number, bubbles as breaking news (internet
substitute), twist in the final clause (rises to the occasion).
"""

import os

TITLE = "Promoted: Head of Household"

ENTRY = (
    "When the Wi-Fi dies, I feed the sourdough starter I have kept "
    "alive since 2021, read its bubbles like breaking news, take "
    "its silence as a second opinion, and promote it to head of "
    "household until something here rises to the occasion."
)


def validate(entry: str) -> None:
    # Kit gate: /output/entry.txt UTF-8, 1-240 chars, one sentence,
    # not only white space, no links or account names.
    assert 1 <= len(entry) <= 240
    assert entry.strip() == entry and entry.strip()
    assert entry.count(".") == 1 and entry.endswith(".")
    assert "http" not in entry and "@" not in entry


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
