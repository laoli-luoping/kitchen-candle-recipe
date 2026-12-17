#!/usr/bin/env python3
"""Writes the candle recipe entry to output/entry.txt (<=1000 characters)."""
import os

ENTRY = "Midnight Library Candle (inspired-by, original home recipe)\n\nInspired only by the publicly listed notes of Mahogany Teakwood - rich mahogany, black teakwood, dark oak, frosted lavender. This is my own blend, not the brand's formula.\n\nFor one 200 ml jar (about 70 mm wide):\n- 180 g soy-coconut container wax\n- 14 g fragrance total (about 8% load): 8 g mahogany-teakwood type oil, 4 g dark oak/cedar type oil, 2 g lavender oil\n- 1 cotton wick, CD-12 size (or ECO 8), glued to the jar base\n\nSteps:\n1. Melt the wax in a pouring jug set in hot water until it reaches 75 C.\n2. Take it off the heat, cool to 60 C, stir in the fragrance slowly for 2 minutes.\n3. Pour at about 55 C into the jar, centre the wick, and leave undisturbed.\n4. Cure 7-10 days before the first burn; trim the wick to 5 mm.\n\nSafety: never leave a burning candle unattended, and burn no more than 4 hours at a time."

def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry length out of range: {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {path} ({len(ENTRY)} chars, limit 1000)")

if __name__ == "__main__":
    main()
