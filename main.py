#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan (make.fun).

Writes one funny sentence spelling out the plan for when the Wi-Fi
dies completely to /output/entry.txt.
"""
import os
import sys

LINE = (
    "When the Wi-Fi dies, I unplug the router, count to ten like I'm "
    "defusing a bomb, plug it back in, and accept everyone's thanks "
    "like I built the internet."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 240:
        print(f"entry must be 1-240 chars, got {len(text)}", file=sys.stderr)
        return 1
    if text.count("\n") or text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    # Brief bans links, account names and personal details: reject URL
    # fragments and @-mentions outright so a bad line fails loudly.
    for banned in ("http://", "https://", "www.", "@"):
        if banned in text:
            print(f"entry must not contain links or mentions ({banned})", file=sys.stderr)
            return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
