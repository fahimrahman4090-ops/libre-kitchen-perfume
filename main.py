"""Libre-inspired kitchen perfume: original blend, exact grams.

Top/heart/base follow Libre's public notes; every amount is weighed
for one 30g bottle a beginner can finish at a kitchen table.
"""

from pathlib import Path

ENTRY = """LIBRE-INSPIRED KITCHEN PERFUME (original, one 30g bottle)
Cosmetic-grade oils; weigh on a 0.01g scale:
TOP: lavender 1.50g, mandarin 0.75g, blackcurrant 0.45g, petitgrain 0.60g
HEART: orange blossom 0.90g, jasmine 0.60g (lavender carries through)
BASE: musk 0.60g, vanilla 0.30g, cedar 0.20g, ambergris accord 0.10g
CARRIER: perfumer's alcohol 24.00g. Total 30.00g.
METHOD: 1) Stir base, heart, then top oils in a glass beaker, 1 minute. 2) Add alcohol slowly, stir 2 minutes, funnel into a dark 30ml spray bottle. 3) Macerate 14 days in a cool dark cupboard: shake gently daily for 7 days, then rest. 4) Test on a paper strip; if sharp, rest 7 more days.
SAFETY: Patch-test one spray inside the elbow, wait 24 hours, stop if it itches or reddens; keep from flames, eyes and broken skin."""

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: UTF-8 text, 1-800 characters, never blank.
    assert 1 <= len(ENTRY) <= 800 and ENTRY.strip()
    # Formula check: the weighed ingredients total exactly 30.00g.
    grams = [1.50, 0.75, 0.45, 0.60, 0.90, 0.60, 0.60, 0.30, 0.20, 0.10, 24.00]
    assert abs(sum(grams) - 30.00) < 1e-9
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
