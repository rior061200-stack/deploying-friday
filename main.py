#!/usr/bin/env python3
"""Deploying on a Friday — make.fun entry.

Writes one original funny line (126 characters, inside the 1-140 gate)
to /output/entry.txt. The joke: a cautious 1% Friday rollout whose
entire 1% turns out to be the CEO screen-sharing live to 30 investors
one minute later. No trailing newline, so two runs are byte-identical.
"""

ENTRY = (
    "I set the Friday deploy to 1% of users at 4:52 p.m.; by 4:53 "
    "the CEO, screen-sharing to 30 investors, was our entire 1%, live."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
