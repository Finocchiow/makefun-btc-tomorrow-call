"""BTC Tomorrow: The Sharpest One-Line Call entry.

Writes one line, at most 160 characters: an exact BTC/USD closing
price for Friday, 11 December 2026, and the one macro catalyst that
gets it there, to /output/entry.txt, falling back to a local output/
folder when /output is absent.
"""

import os

LINE = (
    "Bitcoin closes Friday at $49,410, clearing the $49,351 pivot as "
    "a soft November CPI print squeezes shorts out of the hawkish Fed dip."
)


def main():
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
