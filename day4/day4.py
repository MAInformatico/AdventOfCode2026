import sys

def part_1(puzzle):    
    instructions = 0
    for instruction in puzzle:
        instructions += get_min_instructions(instruction)

    return instructions

def get_min_instructions(instruction):
    size = len(instruction)

    for k in range(1, size + 1):
        pattern = [None] * k
        valid = True

        for i in range(size):
            color = instruction[i]
            position = i % k
            if color == '?':
                continue

            if pattern[position] is None:
                pattern[position] = color
            elif pattern[position] != color:
                valid = False
                break
            
        if valid:
            return k

def part_2(puzzle):
    return get_min_instructions(puzzle)



def day_4(filename, first=True):
    with open(filename) as file:        
        
        if first:
            puzzle = file.read().strip().splitlines()
            return part_1(puzzle)

    
        puzzle = file.read().replace('\n', '').strip()
        return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day4 part 1: {day_4(arg, True)}')
        print(f'day4 part 2: {day_4(arg, False)}')