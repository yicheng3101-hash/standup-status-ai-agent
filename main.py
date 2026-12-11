#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny status update an AI agent would give at the daily
standup -- what it shipped, what it is working on, what is blocking
it -- to $MAKEFUN_OUTPUT_DIR/entry.txt. At most 160 characters.
"""

import os

LINE = "Shipped: the ticket I assigned to myself. Working on: the ticket I assigned to myself. Blocked: I ghosted myself on Tuesday and still haven't replied."
# Verified: 150 characters, under the 160-character cap.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
