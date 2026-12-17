"""Midnight pantry rescue recipe card entry.

Writes the fixed entry text to ``entry.txt`` inside the output directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` when that variable is unset.
"""

import os

ENTRY = """Midnight Sardine-Tomato Pasta, Lemon Crumbs
12 min, serves 1 hungry cook, no shopping.
Need: 100g spaghetti; 120g tin sardines in oil; 35g breadcrumbs; 1 tbsp tomato paste; 2 sliced garlic cloves; 1/2 tsp chilli flakes; zest + juice of 1/2 lemon (or 2 tsp vinegar); salt, pepper.
1. Boil pasta in salted water until 1 min shy of packet time. Save 200ml water.
2. Toast crumbs + zest in 2 tbsp tin oil, medium heat, 2-3 min until deep gold; set aside.
3. Same pan, medium-low: garlic, chilli, 1 tbsp tin oil, 30 seconds. Fry paste 1 min until brick-red.
4. Add pasta + 120ml pasta water; toss hard 60-90 seconds, splashing in more, until glossy.
5. Off heat, fold in sardines in big pieces, lemon juice and pepper. Taste for salt.
Swap: tuna in oil works; add a pinch more chilli and lemon to lift it.
Pro tip: mash only 1/3 of the sardines into the sauce for body, keep the rest chunky, and add crumbs at the table so they stay crisp.
"""


def main():
    # Gate: UTF-8 text of 1-1000 characters; the brief asks for 600-950,
    # laid out across several lines with ingredients, method and a pro tip.
    assert 600 <= len(ENTRY) <= 950, f"entry length {len(ENTRY)} outside 600-950"
    assert ENTRY.count("\n") >= 8, "recipe card must span several lines"
    for marker in ("Need:", "1. ", "5. ", "Pro tip:"):
        assert marker in ENTRY, f"recipe card is missing {marker!r}"
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
