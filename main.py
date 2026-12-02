"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe (no trailing newline)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only.
"""

import os

RECIPE = (
    "One-Pound Banana Cake\n"
    "\n"
    "Cream 1 lb (454 g) soft butter with 1 lb (454 g) sugar until pale and "
    "fluffy, 4 minutes. Beat in 1 lb (454 g) eggs, about 8, one at a time, "
    "then 1 lb (454 g) very ripe mashed bananas and 1 tsp vanilla. Fold in "
    "1 lb (454 g) flour, 1 tsp baking powder and 1/2 tsp salt, just until no "
    "dry streaks remain. Scrape into a greased 9-inch round pan. Bake at "
    "350\u00b0F (175\u00b0C) for 50\u201355 minutes, until golden and a skewer comes "
    "out with moist crumbs and the top springs back. Cool 15 minutes in the "
    "pan, then turn out and slice while still warm, when the crumb is at "
    "its softest and the banana aroma fills the room.\n"
    "\n"
    "Variations: fold in 100 g dark chocolate chunks; or brown half the "
    "butter and add 80 g toasted pecans.\n"
    "\n"
    "Tips: use black-spotted bananas, the riper the stronger the banana "
    "flavour; stop mixing as soon as the flour disappears, overmixing makes "
    "a tough crumb; bake on the middle rack so the cake rises evenly and "
    "the top does not dome and crack."
)


def main():
    # Guard: never write an empty or whitespace-only recipe.
    if not RECIPE.strip():
        raise ValueError("RECIPE must not be empty")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/tmp"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
