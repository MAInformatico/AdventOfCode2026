import sys
import re


def part_1(puzzle):
    reachable = {0}

    for _ in range(3):
        next_reachable = set()

        for current in reachable:
            for button in puzzle:
                next_reachable.add(get_operation(button, current))

        reachable = reachable | next_reachable

    return sum(reachable)
    

def get_operation(code, current):
    A = re.fullmatch(r'\[(\d+)\]', code)
    if A:
        if current == 0:
            return int(A.group(1))
        return int(str(current) + A.group(1))

    B = re.fullmatch(r'\[\*(\d+)\]', code)
    if B:
        return current * int(B.group(1))

    C = re.fullmatch(r'\[/(\d+)\]', code)
    if C:
        return current // int(C.group(1))

    D = re.fullmatch(r'\[(\d+)->(\d+)\]', code)
    if D:
        return int(str(current).replace(D.group(1), D.group(2)))

    if code == '[oct]':
        return int(oct(current)[2:])

    if code == '[bksp]':
        return int(str(current)[:-1] or '0')

    raise ValueError(f"Unknown operation: {code}")


def part_2(puzzle):    
    reachable = {0}
    pending = [0]

    while pending:
        current = pending.pop()

        for button in puzzle:
            new_value = get_operation_part_2(button, current)

            if new_value not in reachable:
                reachable.add(new_value)
                pending.append(new_value)

    return sum(reachable)


def get_operation_part_2(code, current):
    result = 0

    A = re.fullmatch(r'\[(\d+)\]', code)
    if A:
        if current == 0:
            return int(A.group(1))
        result = int(str(current) + A.group(1))

    B = re.fullmatch(r'\[\*(\d+)\]', code)
    if B:
        result = current * int(B.group(1))

    C = re.fullmatch(r'\[/(\d+)\]', code)
    if C:
        result = current // int(C.group(1))

    D = re.fullmatch(r'\[(\d+)->(\d+)\]', code)
    if D:
        result = int(str(current).replace(D.group(1), D.group(2)))

    if code == '[oct]':
        result = int(oct(current)[2:])

    elif code == '[bksp]':
        result = int(str(current)[:-1] or '0')

    elif not (A or B or C or D):
            raise ValueError(f"Unknown operation: {code}")

    if result > 9999:
        return current

    return result


def day_5(filename, first=True):

    with open(filename) as file:        
        puzzle = re.findall(r'\[[^\]]+\]', file.read())


    if first:
        return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day5 part 1: {day_5(arg, True)}')
        print(f'day5 part 2: {day_5(arg, False)}')