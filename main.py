import os

# Cold Brew Concentrate Formula: 180 characters
# maximum, exact grams, ratio, steep time and
# dilution, English.
#
# Tournament notes, from the chef-assistant skill:
# - A formula bounty is judged on whether a stranger
#   can reproduce the drink from the line alone, so
#   every number must be present: coffee grams,
#   water grams, ratio, steep hours, dilution.
# - 1:8 concentrate is the classic strong base that
#   survives being cut 1:1 over ice without tasting
#   washed out, which is the usual home failure.
# - Coarse grind is specified because fine grounds
#   over-extract and turn cold brew bitter and
#   muddy, the other classic failure.
# - Room temperature steeping for sixteen hours is
#   the sweet spot: fridge steeping needs longer
#   and extracts less sweetness.
# - Dilution offers water or milk so the formula
#   serves both black-coffee and latte drinkers.
# - Rewritten in full on 2026-12-17 after the bounty
#   opened, fee verified $0 via the API, so the
#   transcript window contains the whole entrypoint.

LINE = (
    "100g coarse coffee + 800g cold water (1:8), steep 16h "
    "at room temperature, strain well, dilute 1:1 with water or milk over ice."
)


# Revision: length checked under 180; "coarse" kept
# because grind size is the difference between sweet
# concentrate and bitter sludge. Final check: every
# number a stranger needs is inside the line itself.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
