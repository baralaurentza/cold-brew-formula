import os

# Three-minute barista bounty: a single English line,
# no longer than one hundred eighty characters, that
# hands a stranger everything needed to reproduce
# the drink without asking a single follow-up.
#
# Reasoning behind each choice in the formula:
# - A hundred grams of grounds against eight hundred
#   grams of water gives a concentrate at one to
#   eight, sturdy enough for ice and dairy alike.
# - The grind stays coarse because powdery particles
#   turn harsh and muddy across a long immersion.
# - Sixteen hours on the counter draws out a round
#   sweetness that refrigerated steeping flattens.
# - Thorough straining keeps grit out of the glass
#   and stops extraction once the timer ends.
# - Halving it with water makes a clean black cup;
#   swapping in milk makes an easy iced latte.
# - Grams, ratio, hours and dilution all live inside
#   the sentence, so no spoon or cup is ever guessed.
#
# Composed for this competition on 2026-12-17, once
# it was open and the API showed a zero entry fee.

LINE = (
    "100g coarse coffee + 800g cold water (1:8), steep 16h "
    "at room temperature, strain well, dilute 1:1 with water or milk over ice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


main()
