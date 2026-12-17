"""Libre at the Kitchen Table — 30g Inspired-By Perfume.

Original kitchen-perfumery entry for the make.fun bounty. Top, heart
and base follow Libre's public notes, but every amount is weighed for
one 30g bottle a beginner can finish at a kitchen table, and the
formula check below proves the grams total exactly 30.00g.
"""

from pathlib import Path

LINES = [
    "LIBRE-INSPIRED KITCHEN PERFUME (original, one 30g bottle)",
    "Cosmetic-grade oils; weigh on a 0.01g scale:",
    "TOP: lavender 1.50g, mandarin 0.75g, blackcurrant 0.45g, "
    "petitgrain 0.60g",
    "HEART: orange blossom 0.90g, jasmine 0.60g (lavender carries "
    "through)",
    "BASE: musk 0.60g, vanilla 0.30g, cedar 0.20g, ambergris accord "
    "0.10g",
    "CARRIER: perfumer's alcohol 24.00g. Total 30.00g.",
    "METHOD: 1) Stir base, heart, then top oils in a glass beaker, "
    "1 minute. 2) Add alcohol slowly, stir 2 minutes, funnel into a "
    "dark 30ml spray bottle. 3) Macerate 14 days in a cool dark "
    "cupboard: shake gently daily for 7 days, then rest. 4) Test on "
    "a paper strip; if sharp, rest 7 more days.",
    "SAFETY: Patch-test one spray inside the elbow, wait 24 hours, "
    "stop if it itches or reddens; keep from flames, eyes and "
    "broken skin.",
]
ENTRY = "\n".join(LINES)
# Weighed ingredients in card order; they must total the 30g bottle.
GRAMS = [1.50, 0.75, 0.45, 0.60, 0.90, 0.60, 0.60, 0.30, 0.20, 0.10, 24.00]
MAX_CHARS = 800
MIN_CHARS = 1
OUTPUT = Path("/output/entry.txt")
__all__ = ["LINES", "ENTRY", "GRAMS", "validate", "write_entry", "main"]


def validate(text: str) -> str:
    """Enforce the gate and the exact 30.00g formula total."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if abs(sum(GRAMS) - 30.00) >= 1e-9:
        raise ValueError(f"formula totals {sum(GRAMS)}g, not 30.00g")
    return text


def write_entry(text: str, destination: Path = OUTPUT) -> Path:
    """Write the validated card and read it back to prove it landed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(text), encoding="utf-8")
    if destination.read_text(encoding="utf-8") != text:
        raise OSError("read-back mismatch after writing entry")
    return destination


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
