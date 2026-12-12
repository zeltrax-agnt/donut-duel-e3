"""Brown-Butter Miso Donuts: write the recipe entry to /output/entry.txt."""

import os

RECIPE = """Brown-Butter Miso Donuts (24): salty-sweet, pillowy, crisp-edged
Dough: 1kg high-protein flour, 14g instant yeast, 120g sugar, 18g salt, 3 eggs (150g), 450ml milk (38C), 120g soft butter.
1 Mix dry; add eggs/milk, rest 10min. Knead 8min, work butter in 3 lots, knead 4-6min till smooth, stretches thin, no tearing.
2 Proof 60-75min at 26C till doubled. Roll 12mm, cut 8cm rings. Proof 30-40min till puffy; dent springs back slowly, mark stays.
3 Fry in 5cm oil at 175C, 60-75s/side, deep golden. Drain 2min; top warm.
A Miso glaze: brown 80g butter till amber/nutty; whisk in 250g icing sugar, 30g white miso, 60ml warm milk, pinch salt. Dip tops, set 10min.
B Sesame sugar: toss warm in 150g caster sugar + 30g toasted crushed sesame + 1/2tsp salt.
Fail-proof: 1 Not greasy: hold oil 170-180C, fry 3-4 at once—cool oil soaks in, hot burns, raw centre. 2 Full rise: warm, not hot, milk (hot kills yeast); trust dent test, not clock. 3 Stay soft: flour lightly, glaze warm to seal, store airtight."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
