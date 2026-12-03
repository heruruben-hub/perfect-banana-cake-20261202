# SPDX-License-Identifier: MIT
"""One Pound, One Perfect Banana Cake — writes the recipe entry."""

import os

# Competition limit: the written entry must stay within 1,000 characters.
MAX_ENTRY_CHARS = 1000

ENTRY = """One Pound, One Perfect Banana Cake
Tender, golden, banana-fragrant.
1 lb (454g) each: plain flour, soft unsalted butter, caster sugar, eggs in shell (~8 large), peeled very ripe black-speckled bananas. Plus 2 tsp (8g) baking powder, 1 tsp (6g) salt, 2 tsp (10ml) vanilla.
1. Heat 160°C/320°F (140°C fan); line two 900g loaf tins.
2. Mash banana chunky; whisk flour, baking powder, salt.
3. Beat butter+sugar 4-5 min, pale/fluffy. Add eggs singly, then vanilla (spoonful flour if curdling).
4. Fold in banana, then flour mix in 3 lots, just mixed. Split, level, shallow centre dip.
5. Bake 55-65 min till deep-golden, risen; skewer has moist crumbs, not wet batter. Rest 15 min in tins, then rack.
Variations: 1) fold 5 oz (150g) toasted walnuts + 1 tsp (3g) cinnamon; 2) swirl 3.5 oz (100g) melted dark chocolate on top.
Tips: 1) Moist: don't overbake; wrap cooled overnight. 2) Even rise: room-temp butter/eggs; don't open oven before 45 min. 3) Flavour: blackest bananas; rest a day, then slice."""


def main() -> None:
    # Equal one-pound weights keep the crumb tender and the recipe memorable.
    if len(ENTRY) > MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {MAX_ENTRY_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
