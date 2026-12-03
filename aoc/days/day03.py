"""Day 3: Foggy Forest"""


def part1(data: str) -> int:
    grid = [list(line) for line in data.splitlines()]
    rows, cols = len(grid), len(grid[0])
    squares = 0

    for x in range(rows):
        for y in range(cols):
            if grid[x][y] == '#':
                for next_y in range(y + 1, cols):
                    side = next_y - y
                    if x + side >= rows:
                        break
                    if (grid[x][next_y] == '#'
                            and grid[x + side][y] == '#'
                            and grid[x + side][next_y] == '#'):
                        squares += 1

    return squares


def part2(data: str) -> int:
    grid = [list(line) for line in data.strip().splitlines()]
    rows, cols = len(grid), len(grid[0])
    squares = part1(data)

    def tree(x, y):
        return 0 <= x < rows and 0 <= y < cols and grid[x][y] == '#'

    for x in range(rows):
        for y in range(cols):
            if grid[x][y] == '#':
                for dx in range(1, rows):
                    for dy in range(1, cols):
                        if tree(x + dx, y + dy):
                            if tree(x + dx + dy, y + dy - dx):
                                if tree(x + dy, y - dx):
                                    squares += 1

    return squares