#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry.

Writes the pitch verbatim to /output/entry.txt.
Standard library only. Entry text is 551 characters, inside the 1-600 gate.
"""

import os

ENTRY = (
    "No powder, no shake, no compromise: just a kilo of pizza that happens to carry 148 g of protein. "
    "Knead 200 g bread flour (24 g) with 200 g Greek yoghurt (20 g) — five minutes, no yeast. "
    "Garlicky passata, 150 g sliced chicken breast (46 g), 100 g ham (18 g), 120 g low-fat mozzarella (29 g) and 30 g Parmesan (11 g). "
    "Twelve minutes at 240°C and the ham crisps, the cheese bubbles, the crust goes golden outside and soft inside. "
    "One kilo, 148 g of protein, 37 g a quarter, everything shop-bought. "
    "Dinner in twenty minutes — real food, doing the numbers."
)


def main():
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside 1-600 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
