#!/usr/bin/env python3
"""Dog text: lowercase negotiator, sandwich lands last."""
from pathlib import Path

PARTS = ("human. the squirrel is back. i have negotiated: he gets the ",
         "yard, you get to come home early, i get the sandwich you were saving.")


def build_line():
    line = "".join(PARTS).strip()
    assert line.startswith("human.")
    assert "squirrel" in line and "sandwich" in line
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    return line


def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
