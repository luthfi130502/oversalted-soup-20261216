"""Save the Oversalted Soup: write one short rescue plan to entry.txt."""

import os

PLAN = """1. Ladle one third of the broth (about 1.5 litres) into a container and freeze as seasoned stock, so nothing is wasted.
2. Refill with 1.5 litres of hot water. Add 2 diced potatoes and 2 sliced carrots, with no salt.
3. Simmer 12 minutes, until the new vegetables are just tender. Taste.
4. Stir in the juice of half a lemon, 1 teaspoon of sugar and 2 tablespoons of cream or olive oil. Taste again; still sharp, swap another mugful of broth for water.
5. Serve at once with plain bread.
Why it works: replacing a third of the broth cuts the salt by about a third, while acid, sweetness and fat rebalance the flavour.
"""


def main() -> None:
    assert len(PLAN) <= 780, len(PLAN)
    assert len(PLAN.split()) <= 120, len(PLAN.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PLAN)


if __name__ == "__main__":
    main()
