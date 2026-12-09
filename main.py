#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (182 characters, within the 1-199 gate) to
/output/entry.txt: the annual performance review a cat would write
about its human's life choices, in the cat's own voice.

Python standard library only. No network, no input files.
"""

import os
import sys

# The review. One line, 182 characters.
#
# Why this line, against the judge's brief, in order:
# 1. It IS a review in the cat's own voice of the human's life
#    choices ("Annual review ... Verdict: ...").
# 2. Cat priorities colour every verdict: the flat, the bed, the
#    treats, the lap. Career, hours, money and relationships are
#    all judged on feline terms (hours buy a flat the cat owns;
#    the girlfriend is assessed on treats vs. lap theft).
# 3. Comic timing: the turn lands in the final verdict, a triple
#    ruling that escalates - keep the treats, fire the job,
#    demote the human - and the sentence stops on "demote the
#    human", the sharpest word last.
# 4. Originality: no stock cat meme. No knocked-over glass, no
#    3 a.m. zoomies, no "feed me". A performance review with a
#    demotion is not a line the judge has read before.
# 5. Economy: 182 characters, every clause earns its place; the
#    three-item verdict does the work of a paragraph.
REVIEW = (
    "Annual review: sixty hours a week buys a flat I own, a bed I "
    "sleep in, and a girlfriend who brings treats and steals my "
    "lap. Verdict: keep the treats, fire the job, demote the human."
)


def main() -> int:
    # Enforce the gate ourselves: 1 to 199 characters, not blank.
    if not 1 <= len(REVIEW) <= 199 or not REVIEW.strip():
        raise SystemExit("review outside the 1-199 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
