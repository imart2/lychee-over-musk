"""Write the layered DIY perfume recipe to /output/entry.txt."""

import os

ENTRY = """Lychee Over Musk — layered Coco Mademoiselle-inspired perfume
Twist: layer it, so the citrus can be refreshed instead of fading in one bottle. Use craft-store fragrance/essential oils.
1) Roll-on (base + heart): in a 10 ml roll-on add white musk 6 drops, vanilla 4, patchouli 2, vetiver 1; then May rose 6, jasmine 5, lychee 4. Fill with fractionated coconut or jojoba oil; roll between palms.
2) Mist (top): in a 10 ml spray add Sicilian orange 10 drops, bergamot (FCF, sun-safe) 8, white musk 2. Fill with perfumer's alcohol or high-proof vodka; shake 30 seconds.
3) Rest overnight in a dark cupboard — no weeks of macerating. Patch-test your inner elbow; if calm, roll on wrists/neck, wait a minute, mist over. Re-mist citrus at lunch while the floral-musk base stays."""


# All nine public notes must appear: top (orange, bergamot), heart
# (May rose, jasmine, lychee), base (patchouli, vetiver, vanilla, white musk).
REQUIRED_NOTES = (
    "Sicilian orange", "bergamot", "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
)


def main() -> None:
    # Gate: UTF-8 text, 1-800 characters, not only white space.
    assert 1 <= len(ENTRY) <= 800 and ENTRY.strip(), len(ENTRY)
    for note in REQUIRED_NOTES:
        assert note in ENTRY, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
