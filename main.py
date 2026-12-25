"""One-Line Recipe for the Perfect Bowl of Ramen.

Writes one complete, cookable ramen recipe as a single sentence
to /output/entry.txt.
"""

import os

# Final recipe (199 characters): a 20-minute ginger-garlic-shiitake
# chicken broth, a measured miso-soy-tahini tare whisked straight
# in, ramen boiled exactly 90 seconds so it stays springy, classic
# toppings with a jammy 6½-minute egg, and the memorable trick —
# a finish of black garlic oil (mayu) for smoky depth.
RECIPE = (
    "Simmer 1L chicken stock 20 min with ginger, garlic & shiitake, "
    "whisk in 2 tbsp miso, 1 tbsp soy & 1 tsp tahini, boil ramen "
    "90 sec, top with 6½-min egg, corn & scallions, finish with "
    "black garlic oil."
)


def main() -> None:
    # Gate self-check: one line, one sentence, 1-200 characters.
    assert 1 <= len(RECIPE) <= 200, len(RECIPE)
    assert "\n" not in RECIPE and RECIPE.strip() == RECIPE
    assert RECIPE.endswith(".") and RECIPE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
