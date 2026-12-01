from aoc.days import day01

EXAMPLE = """line one
line two"""


def test_part1():
    assert day01.part1(EXAMPLE) == "Hello, World!"


def test_part2():
    assert day01.part2(EXAMPLE) == "Hello, AoC 2026! (input has 2 lines)"
