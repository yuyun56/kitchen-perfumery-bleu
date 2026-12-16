#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Bleu de Chanel — make.fun entry.

Writes one short DIY perfume recipe in grams to /output/entry.txt.
Notes come only from the public list (lemon, grapefruit, mint,
ginger, cedarwood, sandalwood, incense); amounts sum to a 20.0 g
batch at about 15% fragrance, with mixing and maceration steps and
one patch-test safety note at the end. An original inspired-by
blend, not the proprietary formula.
"""

import os

ENTRY = (
    "Midnight Citrus Cedar — inspired-by recipe, 20.0 g total\n"
    "Top: lemon oil 0.55 g, grapefruit oil 0.45 g, mint oil 0.10 g. "
    "Heart: ginger oil 0.25 g. "
    "Base: cedarwood oil 0.75 g, sandalwood oil 0.55 g, "
    "incense (frankincense) oil 0.35 g. "
    "Perfumer's alcohol 17.00 g.\n"
    "1) Weigh base oils into a clean glass bottle, then ginger, "
    "then the citrus and mint. "
    "2) Add the alcohol, cap, and swirl 30 seconds. "
    "3) Macerate 14 days in a dark cupboard, swirling daily for "
    "the first week. "
    "4) Chill 2 hours, paper-filter into a spray bottle, and rest 48 hours before first wear; the citrus softens and the cedar and incense come forward.\n"
    "Patch test: dab one drop inside your elbow, wait 24 hours, "
    "and do not wear it if redness or itching appears."
)

NOTES = ("lemon", "grapefruit", "mint", "ginger",
         "cedarwood", "sandalwood", "incense")


def validate(text):
    """Gate: every listed note present in grams, patch test last."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    lowered = text.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError(f"recipe is missing the {note} note")
    if " g" not in text:
        raise ValueError("recipe must give gram weights")
    if "patch test" not in lowered:
        raise ValueError("recipe must end with a patch-test note")
    if len(text) > 1200:
        raise ValueError(f"recipe too long: {len(text)} chars")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
