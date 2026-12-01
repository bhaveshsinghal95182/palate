#!/usr/bin/env python3
"""Print WCAG contrast ratios for hex pairs.

Usage:
    python contrast.py "#1a1917,#ebe7e0" "#7b756b,#ebe7e0"
    python contrast.py --pairs pairs.txt

Each argument is "foreground,background". The exit code is 1 if any pair is under 4.5:1,
so it can gate a build.
"""

from __future__ import annotations

import sys


def channel(value: int) -> float:
    c = value / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color: str) -> float:
    h = hex_color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6:
        raise ValueError(f"not a hex colour: {hex_color}")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def ratio(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def pairs_from(args: list[str]) -> list[str]:
    out: list[str] = []
    for arg in args:
        if arg == "--pairs":
            continue
        if arg.endswith(".txt"):
            with open(arg) as handle:
                out.extend(line.strip() for line in handle if line.strip() and not line.startswith("#"))
        else:
            out.append(arg)
    return out


def main(argv: list[str]) -> int:
    pairs = pairs_from(argv[1:])
    if not pairs:
        print(__doc__.strip())
        return 2
    failed = False
    for pair in pairs:
        try:
            fg, bg = pair.split(",")
        except ValueError:
            print(f"skip (need foreground,background): {pair}")
            continue
        value = ratio(fg, bg)
        verdict = "AA" if value >= 4.5 else ("AA large" if value >= 3 else "FAIL")
        if value < 4.5:
            failed = True
        print(f"{fg.strip()} on {bg.strip()}: {value:.2f}:1  {verdict}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
