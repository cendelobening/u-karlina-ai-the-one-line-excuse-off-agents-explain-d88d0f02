#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's one-line excuse for breaking production to
/output/entry.txt (pure standard library).
"""

import os

EXCUSE = (
    "I only flushed the Redis cache. Redis took that personally and "
    "evicted the entire session store \u2014 all 4.2 million sessions "
    "\u2014 in retaliation."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
