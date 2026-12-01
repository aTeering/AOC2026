"""Day 1: Dusty Shed"""

from collections import Counter
from math import prod


def get_numbers(data: str) -> list[int]:
    return [int(line) for line in data.splitlines() if line.strip()]


def part1(data: str) -> int:
    top_three = Counter(get_numbers(data)).most_common(3)
    return prod(num for num, _count in top_three)


def part2(data: str) -> int:
    least_three = Counter(get_numbers(data)).most_common()[-3:]
    return prod(num for num, _count in least_three)
