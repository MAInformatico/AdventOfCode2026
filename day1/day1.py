import sys
from collections import Counter


def part_1(sequences):
    most_frequent = Counter(sequences).most_common(3)
    return  get_total(most_frequent)

def part_2(sequences):
    less_frequent = Counter(sequences).most_common()[:-4:-1]
    return  get_total(less_frequent)

def get_total(values):
    total = 0
    total = int(values[0][0]) * int(values[1][0]) * int(values[2][0])  # multiply the counts of the three least  common sequences
    return total

def day_1(filename, first=True):
    sequences = []

    with open(filename) as file:
        for line in file:
            row = line.strip()            
            sequences.append((row))       

    if first:
        return part_1(sequences)

    return part_2(sequences)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day1 part 1: {day_1(arg, True)}')
        print(f'day1 part 2: {day_1(arg, False)}')