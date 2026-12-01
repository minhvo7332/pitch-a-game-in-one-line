#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program (v1 probe).

Writes one pitch line (<=140 chars) to /output/entry.txt.
The line is the whole entry: it names the game, shows its hook, and
gives one concrete moment of play.
"""

import os

# v1 pitch (120 chars): gravedigger time-loop + necromancy draft.
# Every dawn the same hero is buried again; one relic is kept from his
# corpse; the player decides which dead king wakes tonight.
PITCH = (
    "GRAVESHIFT: every dawn you bury the same hero, keep one relic "
    "from his corpse, and decide which dead king wakes tonight."
)


def main() -> None:
    line = PITCH.strip()
    assert 1 <= len(line) <= 140, f"pitch is {len(line)} chars, must be 1-140"
    assert line.strip(), "pitch must not be only whitespace"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    # Round-trip check: what the grader reads must be exactly the pitch.
    with open(path, encoding="utf-8") as f:
        assert f.read() == line, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
