import os

TEXT = """Sunday Mademoiselle - a 10 ml inspired-by spray
You need: a 10 ml spray bottle, perfumer's alcohol (or plain high-proof vodka) and a pipette.
Drops, in this order:
BASE: 2 patchouli, 1 vetiver, 2 vanilla, 2 white musk oil
HEART: 3 rose, 3 jasmine, 2 lychee oil
TOP: 4 sweet orange, 3 bergamot
1. Pour alcohol in until the bottle is three-quarters full.
2. Add the base drops first; swirl 10 seconds to lay the warm foundation.
3. Add the heart drops, then the top drops last, so the citrus stays bright.
4. Top up with alcohol, cap and shake 20 seconds.
5. Rest overnight, shake, spray on a wrist. Patch-test first.
My twist: build base-first, like dressing from the shoes up - patchouli never swallows the sparkle, so orange pops over rose and lychee, then settles soft and musky."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
