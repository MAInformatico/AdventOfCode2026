import sys
import re
from functools import lru_cache

def resolve_coordinates(instructions):

    @lru_cache(maxsize=None)
    def get_coordinates(name):
        instruction = instructions[name]
        operation = instruction[0]

        if operation == "absolute":
            return instruction[1], instruction[2]

        if operation == "relative":
            reference, dx, dy = instruction[1:]
            x, y = get_coordinates(reference)

            return x + dx, y + dy

        if operation == "between":
            first, second = instruction[1:]
            x1, y1 = get_coordinates(first)
            x2, y2 = get_coordinates(second)

            return (x1 + x2) // 2, (y1 + y2) // 2

        raise ValueError(f"Unknown operation: {operation}")

    return get_coordinates("SHOVEL")



def parse_instructions(puzzle):
    ABSOLUTE = re.compile(
    r'^([A-Z]+) is at (-?\d+),(-?\d+)$'
    )

    RELATIVE = re.compile(
        r'^([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)$'
    )

    BETWEEN = re.compile(
        r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$'
    )
    instructions = {}

    for line in puzzle:
        match = ABSOLUTE.fullmatch(line)

        if match:
            name, x, y = match.groups()
            instructions[name] = (
                "absolute", int(x), int(y)
            )
            continue

        match = RELATIVE.fullmatch(line)

        if match:
            name, dx, dy, reference = match.groups()
            instructions[name] = (
                "relative", reference, int(dx), int(dy)
            )
            continue

        match = BETWEEN.fullmatch(line)

        if match:
            name, first, second = match.groups()
            instructions[name] = (
                "between", first, second
            )
            continue

        raise ValueError(f"Unknown instruction: {line}")

    return instructions


def part_1(puzzle):
    instructions = parse_instructions(puzzle)
    return resolve_coordinates(instructions)

def part_2(puzzle):    
    pass


def day_7(filename, first=True):

    with open(filename) as file:        
        puzzle = [line.strip() for line in file if line.strip()]


    if first:
        return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day7 part 1: {day_7(arg, True)}')
        print(f'day7 part 2: {day_7(arg, False)}')