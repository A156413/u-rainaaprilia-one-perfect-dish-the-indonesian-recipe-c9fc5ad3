#!/usr/bin/env python3
"""Soto Ayam Lamongan -- one perfect Indonesian dish.

Running this program writes a single concrete recipe to
/output/entry.txt: the dish, its ingredients with amounts, and
clear steps a home cook can follow. Standard library only.
The recipe text is kept under 1000 characters, as the gate requires.
"""

import os

RECIPE = """SOTO AYAM LAMONGAN -- East Java golden chicken soup, serves 4

Golden broth scented with lemongrass and turmeric, shredded chicken,
bean sprouts and savoury koya.

INGREDIENTS
- 1 chicken (1.2 kg), quartered; 2 L water; 2 lemongrass; 4 lime leaves;
  2 cm galangal
- Spice paste: 8 shallots, 5 garlic, 3 cm turmeric, 2 cm ginger,
  3 candlenuts, 1 tsp coriander, 1/2 tsp pepper
- 2 tbsp oil, 1 tbsp salt, 1 tsp sugar
- Serve with: 100 g vermicelli (soaked), 100 g bean sprouts, 2 boiled
  eggs, spring onion, lime, sambal
- Koya: 50 g prawn crackers + 1 tbsp fried garlic, pounded

METHOD
1. Simmer chicken with lemongrass, lime leaves, galangal in water,
   35 min, until tender; shred the meat.
"""

RECIPE_TAIL = """2. Fry paste in oil on medium heat, 4-5 min, until dark and nutty;
   stir in with salt and sugar, simmer 10 min.
3. Crisp chicken in oil. Bowl up vermicelli, sprouts, chicken,
   half an egg; ladle over hot broth. Top with koya, spring onion,
   fried shallots; lime, sambal, eat at once.
"""


def main():
    text = RECIPE + RECIPE_TAIL
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(text)
    print(f"[wrote {path}: {len(text)} characters]")


if __name__ == "__main__":
    main()
