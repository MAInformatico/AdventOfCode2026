
import sys

CONNECTIONS = {
    '|': {'N', 'S'},
    '-': {'E', 'W'},
    'F': {'S', 'E'},
    '7': {'S', 'W'},
    'L': {'N', 'E'},
    'J': {'N', 'W'},
    '#': set()
}

OPPOSITE = {
    'N': 'S',
    'S': 'N',
    'E': 'W',
    'W': 'E'
}

DIRECTIONS = {
    'N': (-1, 0),
    'S': (1, 0),
    'E': (0, 1),
    'W': (0, -1)
}

COSTS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

TILES = set(CONNECTIONS.keys()) - {'#'}


def parser_instructions(value):
    return CONNECTIONS[value]


def get_neighbours(puzzle, row, col):
    neighbours = {}

    for direction, (dr, dc) in DIRECTIONS.items():
        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < len(puzzle)
                and 0 <= new_col < len(puzzle[new_row])):
            neighbours[direction] = (new_row, new_col)

    return neighbours


def is_compatible(tile_a, tile_b, direction):
    a_connects = direction in CONNECTIONS[tile_a]
    b_connects = OPPOSITE[direction] in CONNECTIONS[tile_b]

    return a_connects == b_connects


def reconstruct_board(puzzle):
    board = [list(row) for row in puzzle]

    possibilities = {}

    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == '.':
                possibilities[(row, col)] = set(TILES)

    changed = True

    while changed:
        changed = False

        for (row, col), candidates in possibilities.items():

            neighbours = get_neighbours(board, row, col)

            invalid = set()

            for tile in candidates:

                for direction in DIRECTIONS:

                    dr, dc = DIRECTIONS[direction]
                    nr, nc = row + dr, col + dc

                    if direction not in neighbours:
                        if direction in CONNECTIONS[tile]:
                            invalid.add(tile)
                            break
                        continue

                    neighbour = board[nr][nc]

                    if neighbour == '#':
                        if direction in CONNECTIONS[tile]:
                            invalid.add(tile)
                            break
                        continue

                    if neighbour != '.':
                        if not is_compatible(tile, neighbour, direction):
                            invalid.add(tile)
                            break

                    else:
                        neighbour_candidates = possibilities[(nr, nc)]

                        compatible = any(
                            is_compatible(tile, other, direction)
                            for other in neighbour_candidates
                        )

                        if not compatible:
                            invalid.add(tile)
                            break

            if invalid:
                candidates.difference_update(invalid)
                changed = True

    for (row, col), candidates in possibilities.items():
        if len(candidates) == 1:
            board[row][col] = candidates.pop()

    return board


def calculate_time(tile, row, col):
    position_factor = 1 + row + 1000 * col
    return COSTS[tile] * position_factor


def part_1(puzzle):
    board = reconstruct_board(puzzle)

    result = 0

    for row in range(len(board)):
        for col in range(len(board[row])):
            tile = board[row][col]

            if tile in COSTS:
                result += calculate_time(tile, row, col)

    return result


def part_2(puzzle):
    pass


def day_9(filename, first=True):
    with open(filename) as file:
        puzzle = [
            line.strip()
            for line in file
            if line.strip()
        ]

    if first:
        return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'Day 9 part 1: {day_9(arg, True)}')
        print(f'Day 9 part 2: {day_9(arg, False)}')
