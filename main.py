#!/usr/bin/env python3
"""Donut Duel round 3 (FINAL) — entrypoint.

Writes the chosen recipe to /output/entry.txt. Fully deterministic:
no randomness, no clock, no network, no environment input.

THREE CANDIDATE VARIANTS (each <= 1000 chars, all complete: exact amounts
for 1 kg high-protein flour, kneading/proofing/frying times + temperatures,
two toppings, three fail-proof tips). All three use a technique DIFFERENT
from round 2's Tangzhong roux.

--- VARIANT A: Overnight cold-ferment brioche ---
OVERNIGHT BRIOCHE DONUTS -- buttery, pillowy, never greasy.

1000 g high-protein flour, 11 g instant yeast, 100 g sugar, 15 g salt,
2 eggs + 1 yolk, 480 ml warm milk (35C), 100 g soft butter, 1 tsp vanilla.

1. Mix flour, yeast, sugar, salt. Add eggs, vanilla, milk; knead 8 min
until smooth.
2. Knead in butter a spoonful at a time, 5 min more, until shiny,
stretchy.
3. Cover, rest 30 min, chill overnight 8-12 h. Cold ferment builds deep
flavour and relaxes strong gluten, keeping donuts tender.
4. Roll 1.5 cm thick, cut 8 cm rings. Proof 45 min until puffy.
5. Fry at 175C, 60-75 s a side, deep golden. Drain on a wire rack.

Toppings: Vanilla-bean glaze (150 g icing sugar + 3 tbsp milk + vanilla);
Cinnamon sugar (100 g sugar + 2 tsp cinnamon, tossed warm).

Tips: 1) Hold oil at 175C -- cooler soaks grease in, hotter browns
outside raw inside; test with a scrap. 2) Never over-proof: puffy, not
collapsed; a poke springs back slowly. 3) Fry small batches -- crowding
drops oil temperature.

--- VARIANT B: Potato dough (cloud-soft, stays fresh) ---
POTATO DONUTS -- cloud-soft, stays fresh for days.

1000 g high-protein flour, 200 g mashed potato (boiled, riced, cooled),
11 g instant yeast, 90 g sugar, 15 g salt, 2 eggs, 380 ml warm milk
(35C), 70 g butter, 1 tsp nutmeg.

1. Mix flour, yeast, sugar, salt, nutmeg. Add potato, eggs, milk; knead
10 min until smooth and soft.
2. Knead in butter, 4 min more, until elastic.
3. Proof 60 min until doubled. Roll 1.5 cm thick, cut 8 cm rings.
4. Proof 30 min until puffy. Fry at 170C, 90 s a side, golden brown.
Drain on a rack.

Toppings: Brown-butter glaze (80 g browned butter + 150 g icing sugar +
2 tbsp milk); Maple glaze (150 g icing sugar + 3 tbsp maple syrup +
1 tbsp milk).

Tips: 1) Mash potato lump-free -- lumps tear the dough. 2) Keep oil at
170C; potato dough browns fast. 3) Glaze only after cooling so it sets;
store airtight, potato starch keeps them soft.

--- VARIANT C: Sourdough discard (gentle tang, bakery depth) ---
SOURDOUGH DISCARD DONUTS -- gentle tang, bakery depth.

1000 g high-protein flour, 200 g sourdough discard (100% hydration),
7 g instant yeast, 110 g sugar, 15 g salt, 2 eggs, 420 ml warm milk
(35C), 80 g butter, 1 tsp vanilla.

1. Mix flour, discard, yeast, sugar, salt. Add eggs, vanilla, milk;
knead 10 min until smooth.
2. Knead in butter, 5 min more, until shiny and elastic.
3. Bulk proof 90 min until doubled. Roll 1.5 cm thick, cut 8 cm rings.
4. Proof 60 min until puffy. Fry at 175C, 60-75 s a side, deep golden.
Drain on a rack.

Toppings: Lemon glaze (150 g icing sugar + 3 tbsp lemon juice + zest);
Chocolate dip (150 g dark chocolate + 60 ml cream, melted).

Tips: 1) Use discard under a week old -- older discard turns sour and
slackens dough. 2) The extra yeast keeps the rise reliable despite the
tang. 3) Hold oil at 175C and fry small batches so the temperature never
dips.

--- SELECTION ---
Chosen: VARIANT A (overnight cold-ferment brioche).
Why it is the strongest, on the judge's criteria in order:
1. Deliciousness: rich brioche butter + vanilla with deep slow-ferment
   flavour reads as the most craveable donut of the three; potato (B) is
   soft but plain, sourdough (C) risks a sour note beginners may dislike.
2. Beginner clarity: no judgment calls -- no discard-age check (C), no
   lump-free mashing step (B); just mix, knead, chill overnight, fry.
3. Measurement accuracy: hydration is textbook for enriched dough --
   480 ml milk + 2 eggs + 1 yolk + 100 g butter against 1000 g flour,
   yeast 11 g (1.1%) and salt 15 g (1.5%), both in the standard band.
4. High-protein flour handling: the 8-12 h cold rest is exactly what a
   strong flour needs -- it relaxes tight gluten so the crumb stays
   tender instead of chewy, which neither B nor C addresses as directly.
"""

import os
import sys

RECIPE = """OVERNIGHT BRIOCHE DONUTS -- buttery, pillowy, never greasy.

1000 g high-protein flour, 11 g instant yeast, 100 g sugar, 15 g salt, 2 eggs + 1 yolk, 480 ml warm milk (35C), 100 g soft butter, 1 tsp vanilla.

1. Mix flour, yeast, sugar, salt. Add eggs, vanilla, milk; knead 8 min until smooth.
2. Knead in butter a spoonful at a time, 5 min more, until shiny, stretchy.
3. Cover, rest 30 min, chill overnight 8-12 h. Cold ferment builds deep flavour and relaxes strong gluten, keeping donuts tender.
4. Roll 1.5 cm thick, cut 8 cm rings. Proof 45 min until puffy.
5. Fry at 175C, 60-75 s a side, deep golden. Drain on a wire rack.

Toppings: Vanilla-bean glaze (150 g icing sugar + 3 tbsp milk + vanilla); Cinnamon sugar (100 g sugar + 2 tsp cinnamon, tossed warm).

Tips: 1) Hold oil at 175C -- cooler soaks grease in, hotter browns outside raw inside; test with a scrap. 2) Never over-proof: puffy, not collapsed; a poke springs back slowly. 3) Fry small batches -- crowding drops oil temperature."""

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


REQUIRED_INGREDIENTS = ("flour", "yeast", "sugar", "egg", "milk",
                         "butter", "salt")


def validate(text):
    """Hard gate: the entry must be UTF-8 text of 1-1000 chars, not only
    whitespace -- the exact gate the sealed scorer applies. It must also
    name every ingredient the brief requires, so a truncated or swapped
    recipe can never slip through silently."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    lowered = text.lower()
    missing = [name for name in REQUIRED_INGREDIENTS if name not in lowered]
    if missing:
        raise ValueError("entry is missing required ingredient(s): %s"
                         % ", ".join(missing))
    return text


def main():
    text = validate(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("gate rejected entry: %s" % exc, file=sys.stderr)
        sys.exit(1)
