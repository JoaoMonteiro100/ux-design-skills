#!/usr/bin/env python3
"""
Usability problem-discovery calculator.

Uses the well-known model (Nielsen & Landauer): the share of distinct usability
problems you'll uncover with n participants, given an average per-participant
detection rate L, is:

    found = 1 - (1 - L)^n

L ~= 0.31 is the widely-cited average for a moderate study — which is where the
"about 5 users finds ~85%" rule of thumb comes from. Use this to justify a sample
size instead of asserting one, and to show the diminishing returns of more users.

Usage:
    python discovery_rate.py                      # table for n=1..15 at L=0.31
    python discovery_rate.py --users 5            # % found with 5 users
    python discovery_rate.py --users 5 --rate 0.31
    python discovery_rate.py --target 0.90        # users needed to find 90%

L is a study-level estimate, not a guarantee — lower it (e.g. 0.20) for a complex
product or diverse users, and treat the result as directional.
"""
import argparse
import math


def found(n, L):
    return 1 - (1 - L) ** n


def users_for(target, L):
    # smallest n with found(n,L) >= target
    return math.ceil(math.log(1 - target) / math.log(1 - L))


def main():
    ap = argparse.ArgumentParser(description="Usability problem-discovery calculator.")
    ap.add_argument("--users", type=int, help="number of participants")
    ap.add_argument("--rate", type=float, default=0.31,
                    help="per-participant detection rate L (default 0.31)")
    ap.add_argument("--target", type=float,
                    help="target coverage 0-1; prints users needed to reach it")
    args = ap.parse_args()
    L = args.rate
    if not (0 < L < 1):
        print("error: --rate must be between 0 and 1")
        return 2

    if args.target is not None:
        if not (0 < args.target < 1):
            print("error: --target must be between 0 and 1")
            return 2
        n = users_for(args.target, L)
        print(f"to find >= {args.target:.0%} of problems at L={L:.2f}: {n} participants "
              f"(actually {found(n, L):.1%})")
        return 0

    if args.users is not None:
        print(f"{args.users} participants at L={L:.2f} -> ~{found(args.users, L):.1%} "
              f"of usability problems found")
        return 0

    print(f"Problems found by sample size (L={L:.2f}):\n")
    print("  users   % found   marginal gain")
    prev = 0.0
    for n in range(1, 16):
        f = found(n, L)
        print(f"   {n:>3}     {f:>5.1%}      +{f - prev:>4.1%}")
        prev = f
    print("\nDiminishing returns: after ~5 users each added participant finds much less new.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
