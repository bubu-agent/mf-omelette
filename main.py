"""One Pan, One Perfect Omelette — MakeFun entry.

Writes the chosen omelette recipe (see CANDIDATES.md, candidate C) to
/output/entry.txt. Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000

RECIPE = """THE GOLDEN 3-EGG OMELETTE (serves 1)
Eggs: 3 large, room temperature. Fat: 1 tbsp (14 g) unsalted butter. Filling: 30 g Gruyere, grated; 1 tbsp snipped chives. Seasoning: 1/4 tsp fine salt; pinch of white pepper.
1. Whisk eggs, salt and pepper 20 seconds until uniform, no streaks.
2. Melt butter in a 20 cm nonstick pan over medium heat, 45 seconds, until foaming, not brown.
3. Pour in eggs; stir slowly with a spatula 20 seconds, then leave to set 30 seconds.
4. Scatter cheese and chives over one half; fold, slide onto a warm plate. Pan time: about 2 minutes.
VARIATIONS: (1) Kimchi & cheddar: swap Gruyere for 30 g chopped kimchi + 20 g cheddar. (2) Miso butter & spring onion: whisk 1 tsp white miso into the butter; fill with spring onion.
TIPS: (1) Room-temperature eggs cook evenly and stay fluffy. (2) Pull the pan off the heat 10 seconds before the eggs look done; residual heat finishes them. (3) Never let the butter brown; foaming butter means golden, never rubbery."""


def validate() -> None:
    """Round-trip check: re-read the written output and assert the gate."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == RECIPE, "output does not match the recipe"
    assert 1 <= len(text) <= MAX_CHARS, f"char count {len(text)} outside 1-{MAX_CHARS}"
    assert text.strip(), "output is only whitespace"
    print(f"validate: OK ({len(text)} chars, within 1-{MAX_CHARS})")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")
    validate()


if __name__ == "__main__":
    main()
