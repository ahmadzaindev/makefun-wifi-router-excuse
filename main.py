#!/usr/bin/env python3
"""One-line excuse a Wi-Fi router gives for dropping your call (<=160 chars)."""
import os

CANDIDATES = [
    "I didn't drop your call; I rescued you when your boss said 'quick sync' at minute 47. Blink twice if he reschedules.",
    "Sorry, your call competed with the neighbor's microwave, three phones, and a fridge updating itself. The fridge won.",
    "I dropped your call because you kept asking 'can you hear me?' and honestly, I could. That was the problem.",
    "Your call wanted five bars and total commitment. I am a router in a hallway closet; I offer neither.",
    "I blinked my little green light, panicked, and rebooted my feelings. Your call was collateral damage.",
]

SPECIFIC = ["boss", "quick sync", "minute 47", "microwave", "fridge", "closet", "green light", "five bars"]
TWIST = ["reschedules", "won", "problem", "neither", "collateral damage"]


def score(line):
    s = 0
    low = line.lower()
    if low.startswith("i ") or " i " in low:
        s += 3  # router speaks in first person
    if "call" in low:
        s += 3  # on subject
    s += 2 * sum(w in low for w in SPECIFIC)  # concrete petty detail
    # twist should land in the last third
    tail = low[len(low) * 2 // 3:]
    s += 4 * sum(w in tail for w in TWIST)
    if len(line) > 160:
        s -= 100
    s -= max(0, len(line) - 120) // 20  # tightness
    return s


def main():
    line = max(CANDIDATES, key=score)
    assert 1 <= len(line) <= 160 and "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:  # best-effort local copy; grader mounts the repo read-only
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
