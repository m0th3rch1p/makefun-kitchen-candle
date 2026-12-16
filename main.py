#!/usr/bin/env python3
"""Kitchen candle entry for make.fun.

Writes an original, inspired-by Mahogany Teakwood candle recipe to
/output/entry.txt, or to an optional output path given as the first argument.
The recipe uses 150 g soy wax, a 12 g fragrance blend (8% load), and a 0.5 g
cotton wick, for 162.5 g total. Pass --check to print the character and weight
checks without writing a file.
"""

import os
import sys

RECIPE = """Mahogany Teakwood-Inspired Kitchen Candle

Wax & wick: 150 g soy wax (container blend); 1 flat-braided cotton wick, 15 cm, 0.5 g.
Fragrance (12 g, 8% of wax): 4.0 g mahogany, 3.5 g black teakwood, 3.0 g dark oak, 1.5 g frosted lavender. Total poured blend: 162 g.

1. Weigh 150 g wax into a heatproof pouring pitcher.
2. Melt gently in a double boiler, stirring until clear, at 70°C (160°F).
3. Weigh the 12 g fragrance blend into a small cup.
4. Cool wax to 62°C (145°F), add fragrance, and stir gently for 30 seconds.
5. Fix the wick to the center of a clean 240 ml (8 oz) jar with a wick sticker.
6. Pour the 162 g blend slowly to about 1 cm below the rim. Cool undisturbed 3-4 hours.
7. Trim the wick to 6 mm. Cure 48 hours before burning.

Burn safety: Never leave a lit candle unattended; keep it away from drafts, children and pets."""

WAX_G = 150.0
FRAGRANCE_G = 4.0 + 3.5 + 3.0 + 1.5
WICK_G = 0.5


def check() -> None:
    chars = len(RECIPE)
    total_poured = WAX_G + FRAGRANCE_G
    total = total_poured + WICK_G
    load_pct = FRAGRANCE_G / WAX_G * 100.0
    print(f"Characters: {chars} / 1000")
    print(f"Wax: {WAX_G:g} g")
    print(f"Fragrance: {FRAGRANCE_G:g} g ({load_pct:.1f}% of wax)")
    print(f"Poured wax + fragrance: {total_poured:g} g")
    print(f"Total including wick: {total:g} g")
    assert 1 <= chars <= 1000
    assert abs(FRAGRANCE_G - 12.0) < 1e-9
    assert abs(load_pct - 8.0) < 1e-9
    assert abs(total_poured - 162.0) < 1e-9
    assert abs(total - 162.5) < 1e-9
    print("Character and weight checks: OK")


def main() -> None:
    os.umask(0o022)
    args = sys.argv[1:]
    if args and args[0] == "--check":
        check()
        return
    out_path = args[0] if args else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
