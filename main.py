#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun one-line entry.

Writes the entry line to /output/entry.txt, enforcing the competition gate:
1-1000 characters, a single line, not only whitespace. The recipe is a
complete classic banana cake: one pound each of flour, butter, sugar, eggs
and very ripe bananas, amounts in pounds and grams, mixing and baking steps
with times and temperatures, two variation ideas and three fail-proof tips.
"""

import os

LINE = (
    "One-Pound Banana Cake: 1 lb (454 g) flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, "
    "1 lb (454 g) eggs (about 9), 1 lb (454 g) very ripe bananas (about 4). "
    "Cream butter and sugar until pale, beat in eggs one at a time, mash in bananas, fold in flour. "
    "Bake in a lined 9-inch tin at 180C (350F) for 55-60 minutes until a skewer comes out clean. "
    "Cool 10 minutes, then turn out. "
    "Variations: fold in 100 g dark chocolate chips, or swap half the sugar for brown sugar and add a teaspoon of cinnamon. "
    "Tips: use black-spotted bananas for the sweetest crumb; never overmix once the flour is in; "
    "if the top browns early, cover loosely with foil."
)

MAX_CHARS = 1000
MIN_CHARS = 1


def main():
    line = " ".join(LINE.split())
    assert len(line) >= MIN_CHARS, "entry must be at least 1 character"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
