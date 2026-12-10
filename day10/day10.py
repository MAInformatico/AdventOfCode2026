
import sys
from scipy.optimize import linear_sum_assignment
from collections import deque
import heapq
from itertools import count

def part_1(puzzle):
    result = 1

    for region in puzzle:
        grid = region.splitlines()
        result *= solve_region(grid)

    return result


def bfs(grid, start):
    rows = len(grid)
    cols = len(grid[0])

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    queue = deque([start])

    distances = {start: 0}

    while queue:
        r, c = queue.popleft()

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if grid[nr][nc] not in ('.', 'S'):
                continue

            if (nr, nc) in distances:
                continue

            distances[(nr, nc)] = distances[(r, c)] + 1
            queue.append((nr, nc))

    return distances

def solve_region(grid):
    distance_matrix = build_distance_matrix(grid)

    minimum, assignment = minimum_assignment(distance_matrix)

    return minimum



def minimum_assignment(distance_matrix):
    rows, cols = linear_sum_assignment(distance_matrix)

    total = sum(distance_matrix[r][c] for r,c in zip(rows,cols))

    return total, list(zip(rows,cols))



def find_positions(grid, character):
    positions = []

    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == character:
                positions.append((r, c))

    return positions


def find_robots(grid):
    return find_positions(grid, '@')


def find_shelters(grid):
    return find_positions(grid, 'S')


def build_distance_matrix(grid):
    robots = find_robots(grid)
    shelters = find_shelters(grid)

    matrix = []

    for robot in robots:
        distances = bfs(grid, robot)

        row = [
            distances.get(shelter, float('inf'))
            for shelter in shelters
        ]

        matrix.append(row)

    return matrix

def part_2(puzzle):
    result = 1

    for region in puzzle:
        grid = region.splitlines()
        result *= broadcast_astar(grid)

    return result



def move_robots(state, grid, direction):
    rows = len(grid)
    cols = len(grid[0])

    dr, dc = direction

    occupied = set(state)
    moving = set()

    ordered = sorted(
        state,
        key=lambda p: p[0] * dr + p[1] * dc,
        reverse=True
    )

    for r, c in ordered:
        nr = r + dr
        nc = c + dc

        if not (0 <= nr < rows and 0 <= nc < cols):
            continue

        if grid[nr][nc] not in ('.', 'S', '@'):
            continue

        target = (nr, nc)

        if target in occupied and target not in moving:
            continue

        moving.add((r, c))

    new_state = []

    for r, c in state:
        if (r, c) in moving:
            new_state.append((r + dr, c + dc))
        else:
            new_state.append((r, c))

    return tuple(sorted(new_state))



def is_goal(state, shelters):
    return all(pos in shelters for pos in state)


def distances_to_shelters(grid):
    rows = len(grid)
    cols = len(grid[0])

    shelters = find_shelters(grid)

    queue = deque(shelters)
    distances = {pos: 0 for pos in shelters}

    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    while queue:
        r, c = queue.popleft()

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if grid[nr][nc] not in ('.', 'S', '@'):
                continue

            if (nr, nc) in distances:
                continue

            distances[(nr, nc)] = distances[(r, c)] + 1
            queue.append((nr, nc))

    return distances

def heuristic(state, distances):
    robot_distances = [
        distances.get(pos, float('inf'))
        for pos in state
    ]

    if any(d == float('inf') for d in robot_distances):
        return float('inf')

    max_distance = max(robot_distances)

    average_distance = (
        sum(robot_distances) + len(state) - 1
    ) // len(state)

    return max(max_distance, average_distance)


def broadcast_astar(grid):
    robots = find_robots(grid)
    shelters = set(find_shelters(grid))

    start = tuple(sorted(robots))

    distances = distances_to_shelters(grid)

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    if len(robots) > len(shelters):
        return None

    counter = count()

    queue = [
        (heuristic(start, distances), 0, next(counter), start)
    ]

    best_g = {start: 0}

    while queue:
        f, steps, _, state = heapq.heappop(queue)

        if steps != best_g.get(state):
            continue

        if all(pos in shelters for pos in state):
            return steps

        for direction in directions:
            new_state = move_robots(
                state,
                grid,
                direction
            )

            new_steps = steps + 1

            if new_steps >= best_g.get(new_state, float('inf')):
                continue

            best_g[new_state] = new_steps

            h = heuristic(new_state, distances)

            if h == float('inf'):
                continue

            heapq.heappush(
                queue,
                (
                    new_steps + h,
                    new_steps,
                    next(counter),
                    new_state
                )
            )

    return None

def day_10(filename, first=True):
    with open(filename) as file:
        puzzle = file.read().strip().split("\n\n")

    if first:
        return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'Day 10 part 1: {day_10(arg, True)}')
        print(f'Day 10 part 2: {day_10(arg, False)}')
