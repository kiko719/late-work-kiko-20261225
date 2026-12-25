#!/usr/bin/env python3
"""One-line excuse for being late to work.

Angle: the lateness is caused by absurd dedication -- arriving early,
actually reading the dress code, and obeying it so hard it sends the
speaker home again.
"""

from pathlib import Path

# Revised: dropped the stock "Sorry I'm late" opener for the paradox
# hook, added the lobby as the scene, and cut the filler words.
LINE = (
    "I'm late because I arrived early, read the 47-page dress code "
    "in the lobby, and went home to change into compliance."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    try:
        out = Path("/output")
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
