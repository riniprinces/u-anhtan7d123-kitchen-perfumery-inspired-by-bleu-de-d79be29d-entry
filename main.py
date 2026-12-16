#!/usr/bin/env python3
"""Kitchen Perfumery entry generator.

Emits one original inspired-by perfume recipe (grams, 50.00g total)
to /output/entry.txt using only the Python standard library.
"""

from pathlib import Path

# Recipe lines are kept separate so the wording stays easy to audit:
# every ingredient is weighed in grams and the amounts sum to 50.00g.
RECIPE_LINES = [
    "Blue Citrus-Wood (original, inspired by Bleu de Chanel) — 50.00g",
    (
        "Weigh on a 0.01g scale into glass: lemon oil 1.80g, grapefruit oil "
        "1.20g, mint oil 0.30g, ginger oil 0.70g, cedarwood oil 1.40g, "
        "sandalwood oil 1.40g, incense oil 0.70g, perfumer's alcohol "
        "42.50g. Total 50.00g (15% fragrance)."
    ),
    (
        "Add oils first, swirl until blended, then add alcohol slowly and "
        "swirl again. Cap tightly; macerate 3-4 weeks in a cool dark place, "
        "shaking every few days. Rest 48 hours, then decant or filter into "
        "a spray bottle if cloudy. Lemon and grapefruit keep the opening "
        "fresh, mint and ginger add cool spice, and cedarwood, sandalwood "
        "and incense give a smooth dry-woody finish."
    ),
    (
        "Safety: patch-test a drop on inner elbow, wait 24 hours, and stop "
        "if irritation occurs; avoid eyes and broken skin."
    ),
]

ENTRY_TEXT = "\n".join(RECIPE_LINES)
OUTPUT_FILE = Path("/output") / "entry.txt"


def write_entry() -> Path:
    """Create the output directory if needed and write the entry."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY_TEXT, encoding="utf-8")
    return OUTPUT_FILE


def main() -> None:
    destination = write_entry()
    print(ENTRY_TEXT)
    print(f"\n[{len(ENTRY_TEXT)} characters written to {destination}]")


if __name__ == "__main__":
    main()
