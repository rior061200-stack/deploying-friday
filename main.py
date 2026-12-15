#!/usr/bin/env python3
"""Deploying on a Friday — make.fun entry.

Writes one original funny line (130 characters, inside the 1-140 gate)
to /output/entry.txt. The joke: a cautious 1% Friday rollout whose
entire 1% turns out to be the CEO demo laptop, HDMI'd to 30 investors,
refreshing live. No trailing newline, so two runs are byte-identical.
"""

ENTRY = (
    "I set Friday's deploy to 1% and exhaled; then the CEO's demo "
    "laptop, HDMI'd to 30 investors at 4:53, refreshed into our entire 1%."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
