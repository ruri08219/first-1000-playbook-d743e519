#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

Entry: one short plan for making $1,000 in the first week with an AI agent,
written for someone starting with no audience and no capital.
"""
import os

TEXT = (
    # Arithmetic: 3 yeses x $150 = $450; 2 care plans x $290 = $580;
    # $1,030 gross - ~$30 Stripe fees = $1,000 net by day 7.
    "Day 1: your agent scans 60 small Shopify stores and flags the 12 with broken mobile checkout, "
    "then records a 30-second video of each bug. You DM each owner the video with one line: "
    "'$150, fixed today, pay only if it works.' Expect 9 to ignore you; 3 say yes - $450. "
    "Two of the three then prepay a $290 first month of a care plan: $580. Gross $1,030; "
    "Stripe takes about $30. Net $1,000 by day 7. Cost to start: $0. First step today: "
    "find one broken checkout and record the video."
)


def main():
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert 1 <= len(text) <= 900, "entry must be 1-900 chars, got %d" % len(text)
    assert text.strip(), "entry must not be whitespace-only"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
