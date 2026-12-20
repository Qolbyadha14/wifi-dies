"""Wi-Fi Dies v3 entry: crossword in pen, one clue left blank.

Research-again after v2 Round 2 #1,035/5,693 (weak, far from
paid-5): angle-switch, not polish. Saturation scan of 4,121 field
titles (v1 research, titles only, nothing copied): router/reboot
family ~746, candle/vigil/campfire ~298, funeral 172, fridge 103,
houseplant 118, cat 97 saturated; crossword 0, socks 0,
dishwasher 0, thermostat 0 nearly untouched. Chosen vehicle:
crossword done in pen -- grounded kitchen-table ritual, concrete
number (27 clues), twist in the final clause (the finished grid
on the fridge is the router's first news back). One sentence,
nearly full 240-character budget, crisp read aloud.
"""

import os

ENTRY = (
    "When the Wi-Fi dies, I do the crossword in pen at the "
    "kitchen table, finish 27 clues without checking a single "
    "answer, leave 1-down blank, and stick it on the fridge so "
    "the router's first news back is that we managed fine "
    "without it."
)


def validate(entry: str) -> None:
    """Gate check: 1-240 chars, exactly one sentence, one line."""
    assert 1 <= len(entry) <= 240, len(entry)
    assert entry.count(".") == 1 and entry.endswith(".")
    assert "\n" not in entry and entry.strip() == entry


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read().strip() == ENTRY


if __name__ == "__main__":
    main()
