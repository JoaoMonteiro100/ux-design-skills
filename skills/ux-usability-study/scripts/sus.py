#!/usr/bin/env python3
"""
System Usability Scale (SUS) scorer.

The SUS is 10 statements rated 1 (strongly disagree) to 5 (strongly agree),
alternating positive (odd-numbered) and negative (even-numbered) tone. The score
math is fixed and easy to get wrong by hand:

  - odd items (1,3,5,7,9):  contribution = response - 1
  - even items (2,4,6,8,10): contribution = 5 - response
  - SUS = sum(contributions) * 2.5   -> 0..100

Note: a SUS score is NOT a percentage. ~68 is the established average; interpret
against that, not as "68%". Pass one participant's 10 responses, or several
participants (one line / one --responses group each) to get the mean.

Usage:
    python sus.py 4 2 4 2 5 1 4 2 5 1            # one participant, 10 numbers
    python sus.py --responses "4,2,4,2,5,1,4,2,5,1" --responses "3,3,4,2,4,2,3,3,4,2"

Prints each participant's score, the mean, and an interpretation.
"""
import argparse
import sys


def score_one(resp):
    if len(resp) != 10:
        raise ValueError(f"need exactly 10 responses, got {len(resp)}")
    if any(not (1 <= r <= 5) for r in resp):
        raise ValueError("each response must be an integer 1-5")
    total = 0
    for i, r in enumerate(resp):
        total += (r - 1) if i % 2 == 0 else (5 - r)   # i even == item odd (1-indexed)
    return total * 2.5


def interpret(score):
    # Bangor et al. adjective/grade + Sauro acceptability
    if score >= 80.3:
        grade, adj = "A", "excellent"
    elif score >= 74:
        grade, adj = "B", "good"
    elif score >= 68:
        grade, adj = "C", "okay / above average"
    elif score >= 51:
        grade, adj = "D", "poor / below average"
    else:
        grade, adj = "F", "awful"
    accept = "acceptable" if score >= 70 else ("marginal" if score >= 50 else "not acceptable")
    return f"grade {grade} ({adj}); {accept}; benchmark average is ~68"


def main():
    ap = argparse.ArgumentParser(description="Score the System Usability Scale (SUS).")
    ap.add_argument("responses", nargs="*", type=int,
                    help="10 integers (1-5) for a single participant")
    ap.add_argument("--responses", dest="groups", action="append", default=[],
                    help="comma-separated 10 responses; repeat for multiple participants")
    args = ap.parse_args()

    participants = []
    if args.responses:
        participants.append(args.responses)
    for g in args.groups:
        participants.append([int(x) for x in g.replace(" ", "").split(",") if x != ""])
    if not participants:
        print(__doc__)
        return 2

    scores = []
    for i, resp in enumerate(participants, 1):
        s = score_one(resp)
        scores.append(s)
        print(f"participant {i}: SUS {s:.1f}  ({interpret(s)})")
    if len(scores) > 1:
        mean = sum(scores) / len(scores)
        print(f"\nmean SUS: {mean:.1f}  ({interpret(mean)})   n={len(scores)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as e:
        print(f"error: {e}")
        sys.exit(2)
