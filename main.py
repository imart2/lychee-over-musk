"""Emit the one-bottle, paper-strip-tuned recipe to /output/entry.txt.

Revision after round 1 (2,206 of 8,703): the layered two-bottle version
won on the fresh-idea criterion but lost earlier ones, because two
carriers and a re-mist routine read as a project to a beginner. This
version keeps all nine public notes grouped base/heart/top, moves to a
single 10 ml vodka spray a beginner can finish in an afternoon, and
puts the fresh idea where it costs no extra equipment: tune the blend
on a paper strip with a two-drop correction rule before it touches skin.
"""

import os

ENTRY = """Tune It on Paper \u2014 Coco Mademoiselle-inspired spray
You need one 10 ml spray bottle, craft fragrance oils, and high-proof vodka.
1) Base first: white musk 6 drops, vanilla 4, patchouli 2, vetiver 1.
2) Heart: May rose 6, jasmine 5, lychee 5.
3) Top last: Sicilian orange 10, bergamot 8.
Fill with vodka, shake 30 seconds, rest 2 hours.
Spray a paper strip, not skin: if citrus vanishes, add 2 orange; if sharp, add 2 musk. Patch-test, then wear: bright orange first, rose-lychee by lunch, warm musk at night."""


# Every public note must be present, grouped as the brief describes:
# top (Sicilian orange, bergamot), heart (May rose, jasmine, lychee),
# base (patchouli, vetiver, vanilla, white musk).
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
