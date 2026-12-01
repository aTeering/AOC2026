"""Run a day's solution: `uv run main.py 1`"""
import argparse
import importlib
import time

from aoc.utils import read_input


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2026 runner")
    parser.add_argument("day", type=int, help="day number (1-25)")
    args = parser.parse_args()

    module = importlib.import_module(f"aoc.days.day{args.day:02d}")
    data = read_input(args.day)

    for part in ("part1", "part2"):
        start = time.perf_counter()
        result = getattr(module, part)(data)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"Day {args.day} {part}: {result}  ({elapsed:.2f} ms)")


if __name__ == "__main__":
    main()
