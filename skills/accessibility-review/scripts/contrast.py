#!/usr/bin/env python3
"""
WCAG contrast-ratio checker.

Computes the contrast ratio between two colors using the WCAG 2.x relative-
luminance formula, and reports pass/fail against the standard thresholds:

  - 1.4.3 Contrast (Minimum, AA): 4.5:1 normal text, 3:1 large text
  - 1.4.6 Contrast (Enhanced, AAA): 7:1 normal text, 4.5:1 large text
  - 1.4.11 Non-text Contrast (AA): 3:1 for UI components and meaningful graphics

"Large text" = >= 24px (18.66px if bold). Use this instead of eyeballing —
contrast is a precise, testable value, and a review that cites a real ratio is
far more credible than "this looks a bit light".

Usage:
    python contrast.py <foreground> <background>
    python contrast.py "#767676" "#ffffff"
    python contrast.py 767676 fff
    python contrast.py "rgb(118,118,118)" "white"

Exit code is 0 if the pair passes AA for normal text, 1 otherwise (handy in CI).
"""
import re
import sys

NAMED = {
    "black": "000000", "white": "ffffff", "red": "ff0000", "green": "008000",
    "blue": "0000ff", "gray": "808080", "grey": "808080", "silver": "c0c0c0",
}


def parse_color(s: str):
    """Accept #rgb, #rrggbb, rrggbb, rgb(r,g,b), or a basic name -> (r,g,b) 0-255."""
    s = s.strip().lower()
    if s in NAMED:
        s = NAMED[s]
    m = re.fullmatch(r"rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)", s)
    if m:
        return tuple(int(x) for x in m.groups())
    s = s.lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6 or not re.fullmatch(r"[0-9a-f]{6}", s):
        raise ValueError(f"Cannot parse color: {s!r}")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def _lin(c: float) -> float:
    c /= 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb) -> float:
    r, g, b = (_lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg, bg) -> float:
    l1, l2 = relative_luminance(fg), relative_luminance(bg)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def report(fg_s: str, bg_s: str) -> bool:
    fg, bg = parse_color(fg_s), parse_color(bg_s)
    ratio = contrast_ratio(fg, bg)
    checks = [
        ("AA  normal text (>=4.5:1)", ratio >= 4.5),
        ("AA  large text  (>=3:1)", ratio >= 3.0),
        ("AAA normal text (>=7:1)", ratio >= 7.0),
        ("AAA large text  (>=4.5:1)", ratio >= 4.5),
        ("AA  UI / non-text (>=3:1)", ratio >= 3.0),
    ]
    print(f"foreground {fg_s} -> rgb{fg}")
    print(f"background {bg_s} -> rgb{bg}")
    print(f"contrast ratio: {ratio:.2f}:1\n")
    for label, ok in checks:
        print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    return ratio >= 4.5


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    try:
        ok = report(sys.argv[1], sys.argv[2])
    except ValueError as e:
        print(f"error: {e}")
        sys.exit(2)
    sys.exit(0 if ok else 1)
