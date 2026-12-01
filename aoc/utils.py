from pathlib import Path

INPUTS_DIR = Path(__file__).resolve().parent.parent / "inputs"


def read_input(day: int) -> str:
    """Return the raw puzzle input for a day (inputs/dayXX.txt), or '' if missing."""
    path = INPUTS_DIR / f"day{day:02d}.txt"
    return path.read_text().rstrip("\n") if path.exists() else ""
