#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes the recipe to /output/entry.txt."""

import os

ENTRY = """The Crispy Oat-Egg Smash - one pan, ten minutes, ~35 g protein.

Signature move: the oat-toast flip. Toast the oats in butter until they smell nutty, then flood them with egg - the oats set into a crisp golden base instead of going soggy.

Ingredients (1 serving):
- 2 eggs, beaten
- 40 g rolled oats
- 100 g Greek yogurt
- 30 g grated cheddar
- 50 g frozen spinach
- 10 g butter, salt, pepper, pinch of chilli flakes

Steps:
1. Melt the butter in a small pan over medium heat. Add the oats; stir for 2 minutes until they crackle and smell like toasted hazelnuts.
2. Scatter the spinach over the oats; cook 1 minute until thawed.
3. Pour in the eggs. Swirl once, scatter the cheddar on top, lid on, 2 minutes until just set.
4. Slide onto a plate, dollop the yogurt beside it, season, and eat it now, while the edges still crackle under the fork.

Protein: 2 eggs ~12 g + oats ~5 g + yogurt ~10 g + cheddar ~7 g + spinach ~1 g = ~35 g per serving."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
