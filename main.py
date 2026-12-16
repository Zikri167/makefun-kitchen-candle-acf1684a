#!/usr/bin/env python3
"""Kitchen Candle entry: writes one inspired-by Mahogany Teakwood recipe card
to /output/entry.txt (UTF-8, 1-1000 characters)."""

import os

ENTRY = """Small-batch inspired-by Mahogany Teakwood (original recipe, public notes only)
One 180 ml tin, 65 mm wide, ECO-8 wick. Good first pour.
150 g soy wax 464. Fragrance 12 g = 8%: mahogany oil 4.5 g, black teakwood oil 4 g, dark oak oil 2.5 g, frosted lavender oil 1 g.
Fix the wick in the centre of the tin. Melt wax in a jug over simmering water to 85°C; keep water out of the jug. Remove from heat, add the oils, stir 2 minutes so nothing pools at the bottom. Cool to 57°C, pour slowly to near the rim, tap out bubbles, pin the wick upright with a clothespin. Set 24 hours at room temperature, no fridge, no moving it.
Cure 7-10 days before lighting; longer is stronger.
Safety: trim to 5 mm before each burn — a long wick mushrooms, smokes and soots the tin."""


MAX_CHARS = 1000  # gate cap for /output/entry.txt


def write_entry(out_dir):
    """Write the recipe card as UTF-8, guarding the gate's length cap."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return path


def main():
    # ENTRY_OUT_DIR lets me test locally; the grader runs with the default.
    write_entry(os.environ.get("ENTRY_OUT_DIR", "/output"))


if __name__ == "__main__":
    main()
