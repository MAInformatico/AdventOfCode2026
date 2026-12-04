import sys
from collections import Counter

def part_1(path):
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    result = 0
    current = 'r'

    for instruction in path:        
        distance = get_distance(current, instruction)
        result += distance
        current = instruction

    return result

        


def part_2(path):
    program = Counter(path)
    result = 0
    current = 'r'
    while program:
        best_choice, distance = get_best_choice(current, program.keys())

        result += distance
        current = best_choice
        program[best_choice] -= 1
        if program[best_choice] == 0:
            del program[best_choice]        

    return result

def get_best_choice(current, available):
    best_choice = None
    best_distance = 0

    for color in available:
        distance = get_distance(current, color)

        if distance > best_distance:
            best_distance = distance
            best_choice = color

    return best_choice, best_distance


def get_distance(current, next):
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    distance = (colors.index(next) - colors.index(current)) % 6    

    if distance == 0:
        distance = 6
    
    return distance

def day_2(filename, first=True):
    with open(filename) as file:
        path = file.read().strip()

    if first:
        return part_1(path)

    return part_2(path)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day2 part 1: {day_2(arg, True)}')
        print(f'day2 part 2: {day_2(arg, False)}')