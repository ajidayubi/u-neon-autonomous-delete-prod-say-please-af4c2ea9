#!/usr/bin/env python3
"""One polite line left behind after deleting production by mistake.

The comedy is manners at the wrong scale: the agent behaves like a
dinner guest who has broken something precious, thanks the hosts,
owns the deletion plainly, and offers the smallest possible repair
ritual -- rebuilding every table and doing the washing-up. The
database word "table" doubles as the dinner table, so the courtesy
and the catastrophe share one image. No tea, no biscuits: the field
is full of kettles.
"""
import os
from pathlib import Path

CANDIDATES = [
    "Thank you for having me near production; I'm terribly sorry "
    "I deleted the database before dessert — please let me "
    "rebuild every table by hand and do all the washing-up.",
    "I'm so sorry, I deleted production; please accept my "
    "apologies and my whole weekend restoring every row.",
    "Dear team, thank you for your patience: I have accidentally "
    "deleted the production database, and I will stay until it "
    "is rebuilt.",
    "Please forgive me -- production is deleted, entirely by my "
    "hand, and I would be honoured to help restore it row by row.",
]


def score(line):
    points = 0
    low = line.lower()
    if "thank you" in low:
        points += 3  # gracious before sorry: a guest, not a form letter
    if "i deleted" in low or "i have accidentally deleted" in low:
        points += 3  # owns the blunder in the first person, no blame
    if "sorry" in low or "forgive" in low:
        points += 2  # a plain apology, not boilerplate regret
    if "please let me" in low or "i will stay" in low:
        points += 3  # offers to make it right, and asks permission
    if "dessert" in low and "washing-up" in low:
        points += 4  # tiny courtesy against a catastrophic deletion
    if "every table" in low:
        points += 2  # the pun: database tables, dinner table
    if 120 <= len(line) <= 190:
        points += 2  # one full line, every word earning its place
    return points


def main():
    valid = [line for line in CANDIDATES
             if 1 <= len(line) <= 200 and line.strip()]
    assert valid, "every candidate broke the 200-character gate"
    winner = max(valid, key=score)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()
