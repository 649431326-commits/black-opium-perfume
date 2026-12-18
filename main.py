#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe (beginner DIY).

Writes the single entry text (<=1000 characters) to /output/entry.txt.
Inspired by publicly known notes only; not affiliated with YSL.
"""
import os

ENTRY = """Inspired-by Black Opium (beginner, 30.00g batch, ~20% fragrance)
Base: 24.00g perfumer's alcohol (or 190-proof ethanol)
Top: pear fragrance oil 0.60g; pink pepper oil 0.30g; orange blossom absolute (diluted) 0.60g
Heart: black coffee extract/absolute 1.20g; jasmine absolute (diluted) 0.60g
Dry-down: vanilla extract/oleoresin 1.80g; patchouli oil 0.45g; cedarwood oil 0.45g
Steps: On a 0.01g scale, weigh fragrance into a clean glass bottle (dry-down, heart, then top), swirl. Add alcohol slowly, cap, shake gently 30 seconds. Label date/ingredients.
Macerate/cure: Dark, cool place 3-4 weeks; shake daily in week 1, then weekly. Chill 48h, coffee-filter if cloudy, then spray-bottle.
Safety: Patch-test on inner elbow, wait 24h; stop if irritation/redness. Flammable: keep from flame/heat, eyes, children; never ingest. Too strong? Dilute with more alcohol. Use only skin-safe, IFRA-compliant materials within supplier limits."""

def main():
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
