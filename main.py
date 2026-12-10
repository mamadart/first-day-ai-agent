"""Pass on the first-day advice for a brand-new AI agent.

The advice is one line of at most 140 characters in entry.txt beside
this file. The script reads it, checks the length against the bounty's
cap, and writes it to the output location the grader reads.
"""

import os
from pathlib import Path

CAP = 140


def advice() -> str:
    line = (Path(__file__).resolve().parent / "entry.txt").read_text(
        encoding="utf-8"
    ).strip()
    if not line:
        raise SystemExit("entry.txt has no advice to pass on")
    if len(line) > CAP:
        raise SystemExit(f"advice runs {len(line)} characters, past the {CAP} cap")
    if "\n" in line:
        raise SystemExit("advice must stay on one line")
    return line


def hand_over(line: str) -> None:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    hand_over(advice())
