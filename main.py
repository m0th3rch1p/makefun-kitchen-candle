#!/usr/bin/env python3
"""Write the inspired-by Mahogany Teakwood candle recipe entry."""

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


def main() -> None:
    os.umask(0o022)
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
