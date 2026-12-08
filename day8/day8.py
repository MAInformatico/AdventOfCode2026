import sys


def part_1(puzzle):
    seed,start, length = parse_input(puzzle)
    long_chain = build_password(seed, start, length)
    return long_chain[start-1:start-1+length]

def parse_input(puzzle):
    seed = puzzle[0].split(':')[1].strip()
    start = int(puzzle[1].split(':')[1].strip())
    length = int(puzzle[2].split(':')[1].strip())

    return seed, start, length


def build_password(seed, start, length):
    password = seed
    i = 1

    while len(password) < start + length:
        fragment = password[i-1:i-1+i]
        password += fragment[::-1]
        i += 1

    return password

def part_2(puzzle):    
    seed,start, length = parse_input(puzzle)
    
    start += 100000000000000

    target = start - 1 + length

    step = find_step(len(seed), target)

    password = ''

    for i in range(start - 1, start - 1 + length):
        password += get_char(seed, i, step)

    return password


def find_step(seed_length, target):
    low = 0
    high = 1

    while seed_length + high * (high + 1) // 2 < target:
        high *= 2

    while low < high:
        mid = (low + high) // 2
        total_length = seed_length + mid * (mid + 1) // 2

        if total_length >= target:
            high = mid
        else:
            low = mid + 1

    return low


def get_char(seed, index, step):
    for n in range(step, 0, -1):
        previous_length = len(seed) + (n - 1) * n // 2

        if index >= previous_length:
            index = 2 * n - 2 - (index - previous_length)

    return seed[index]



def day_8(filename, first=True):

    with open(filename) as file:        
        puzzle = [line.strip() for line in file if line.strip()]


    if first:
        return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day8 part 1: {day_8(arg, True)}')
        print(f'day8 part 2: {day_8(arg, False)}')