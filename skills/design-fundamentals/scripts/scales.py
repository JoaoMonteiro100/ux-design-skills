#!/usr/bin/env python3
"""
Type-scale and color-ramp generator for design systems.

Two subcommands. Both produce exact, reproducible values so a design system isn't
built on hand-rounded guesses.

TYPE SCALE — a modular scale is a base size multiplied by a ratio at each step:

    python scales.py type --base 16 --ratio 1.25 --up 5 --down 1

    base=16, ratio=1.25 (major third). Prints each step's px and rem.
    Common ratios: 1.125 major-2nd, 1.2 minor-3rd, 1.25 major-3rd,
    1.333 perfect-4th, 1.414 aug-4th, 1.5 perfect-5th, 1.618 golden.

COLOR RAMP — generate an evenly-spaced tint/shade ramp from one base hex by
walking lightness in HSL, and report each stop's contrast vs white and black:

    python scales.py color --base "#2456E0" --steps 9

    Prints hex + contrast-with-white + contrast-with-black for each stop, so you
    can pick text/background pairs that meet WCAG (>=4.5:1 text, >=3:1 UI).
"""
import argparse
import colorsys


# ---------- type scale ----------
def type_scale(base, ratio, up, down):
    rows = []
    for step in range(up, -down - 1, -1):
        px = base * (ratio ** step)
        rows.append((step, px))
    return rows


# ---------- color ----------
def hex_to_rgb(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def _lin(c):
    c /= 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    r, g, b = (_lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(rgb1, rgb2):
    l1, l2 = luminance(rgb1), luminance(rgb2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def color_ramp(base_hex, steps):
    r, g, b = hex_to_rgb(base_hex)
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    # spread lightness from near-white (0.95) to near-black (0.12), keeping hue/sat
    out = []
    for i in range(steps):
        t = i / (steps - 1)
        li = 0.95 - t * (0.95 - 0.12)
        rr, gg, bb = colorsys.hls_to_rgb(h, li, s)
        rgb = (rr * 255, gg * 255, bb * 255)
        out.append(rgb)
    return out


def main():
    ap = argparse.ArgumentParser(description="Type-scale and color-ramp generator.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("type", help="modular type scale")
    t.add_argument("--base", type=float, default=16.0, help="base size in px (default 16)")
    t.add_argument("--ratio", type=float, default=1.25, help="scale ratio (default 1.25)")
    t.add_argument("--up", type=int, default=5, help="steps above base")
    t.add_argument("--down", type=int, default=1, help="steps below base")

    c = sub.add_parser("color", help="color tint/shade ramp with contrast")
    c.add_argument("--base", required=True, help="base hex color, e.g. #2456E0")
    c.add_argument("--steps", type=int, default=9, help="number of stops (default 9)")

    args = ap.parse_args()

    if args.cmd == "type":
        print(f"Type scale - base {args.base:g}px, ratio {args.ratio:g}\n")
        print("  step    px      rem")
        for step, px in type_scale(args.base, args.ratio, args.up, args.down):
            print(f"  {step:>+3}   {px:>6.1f}   {px / 16:>5.3f}")
        return 0

    if args.cmd == "color":
        stops = color_ramp(args.base, args.steps)
        white, black = (255, 255, 255), (0, 0, 0)
        print(f"Color ramp - base {args.base}, {args.steps} stops\n")
        print("  #   hex        vs white   vs black")
        for i, rgb in enumerate(stops):
            print(f"  {i:>2}  {rgb_to_hex(rgb)}   {contrast(rgb, white):>6.2f}     "
                  f"{contrast(rgb, black):>6.2f}")
        print("\nAA text needs >=4.5:1 (>=3:1 large / UI). Pick a stop whose vs-white or "
              "vs-black clears that for your text/background pairing.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
