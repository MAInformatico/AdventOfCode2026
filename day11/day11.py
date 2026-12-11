import sys
import re


def part_1(puzzle):
    acc = 2026

    for line in puzzle:
        if line:
            acc = execute_instruction(line, acc)

    return acc


def execute_instruction(line, acc):
    parts = line.split(" if ")

    operation = parts[0]
    condition = parts[1] if len(parts) > 1 else None

    if condition:
        operator, value = condition.replace("acc ", "").split()
        value = int(value)

        if operator == "<" and acc >= value:
            return acc

        if operator == ">" and acc <= value:
            return acc

    match = re.match(r"acc = acc \+ (-?\d+)", operation)

    if match:
        acc += int(match.group(1))
    else:
        match = re.match(r"acc = (-?\d+) - acc", operation)
        acc = int(match.group(1)) - acc

    return acc


def part_2(puzzle):
    results = [(2026, 2026)]

    for line in reversed(puzzle):
        if line:
            results = reverse_instruction(line, results)

    return sum(end - start + 1 for start, end in results)

def reverse_instruction(line, results):
    possible_values = []

    parts = line.split(" if ")
    operation = parts[0]
    condition = parts[1] if len(parts) > 1 else None

    match = re.match(r"acc = acc \+ (-?\d+)", operation)

    if match:
        operator = "+"
        value = int(match.group(1))
    else:
        match = re.match(r"acc = (-?\d+) - acc", operation)
        operator = "-"
        value = int(match.group(1))

    cond_operator = None
    cond_value = None

    if condition:
        cond_operator, cond_value = condition.replace("acc ", "").split()
        cond_value = int(cond_value)

    for start, end in results:

        # Instrucción ejecutada
        if operator == "+":
            previous = (start - value, end - value)
        else:
            previous = (value - end, value - start)

        if cond_operator == "<":
            previous = intersect(previous, high=cond_value - 1)

        elif cond_operator == ">":
            previous = intersect(previous, low=cond_value + 1)

        if previous:
            possible_values.append(previous)

        # Instrucción no ejecutada
        if condition:
            previous = (start, end)

            if cond_operator == "<":
                previous = intersect(previous, low=cond_value)

            elif cond_operator == ">":
                previous = intersect(previous, high=cond_value)

            if previous:
                possible_values.append(previous)

    return normalize(possible_values)


def intersect(interval, low=None, high=None):
    start, end = interval

    if low is not None:
        start = max(start, low)

    if high is not None:
        end = min(end, high)

    if start <= end:
        return (start, end)

    return None

def normalize(intervals):
    intervals.sort()
    result = []

    for start, end in intervals:
        if result and start <= result[-1][1] + 1:
            result[-1] = (
                result[-1][0],
                max(result[-1][1], end)
            )
        else:
            result.append((start, end))

    return result


def day_11(filename, first=True):

    with open(filename) as file:
        puzzle = file.read().strip().splitlines()

    if first:
        return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day11 part 1: {day_11(arg, True)}')
        print(f'day11 part 2: {day_11(arg, False)}')