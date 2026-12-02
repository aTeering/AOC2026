"""Day 2: Fulminating Farmland"""


def part1(data: str) -> int:
    steps = 0
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    waypoint_length = len(waypoints)
    current_position = waypoints.index('r')

    for step in data:
        destination = waypoints.index(step)
        distance = (destination - current_position) % waypoint_length or waypoint_length
        steps += distance
        current_position = destination

    return steps


def part2(data: str) -> int:
    program = list(data)
    waypoints = ['r', 'v', 'b', 'g', 'y', 'o']
    ordered_program = sorted(program, key=lambda x: waypoints.index(x))

    return part1(''.join(ordered_program)) 
