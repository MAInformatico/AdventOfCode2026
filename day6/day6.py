import sys
from math import isqrt
from collections import deque, Counter


def part_1(puzzle):
    graph = build_graph(puzzle)

    size = get_grid_size(graph)
    corners = get_corners(graph)

    return get_central_node(graph, corners, size)


def build_graph(puzzle: list[str]) -> dict[int, set[int]]:
    graph = {}

    for line in puzzle:
        node, connections = line.split('-')

        node = int(node)
        neighbors = map(int, connections.split(','))

        graph.setdefault(node, set())

        for neighbor in neighbors:
            graph[node].add(neighbor)
            graph.setdefault(neighbor, set()).add(node)

    return graph

def get_grid_size(graph):
    total_nodes = len(graph)
    size = isqrt(total_nodes)

    if size * size != total_nodes:
        raise ValueError("The number of nodes is not a perfect square")

    return size

def create_grid(size):
    return [[None for _ in range(size)] for _ in range(size)]

def analyze_degrees(graph):
    return Counter(len(neighbors) for neighbors in graph.values())


def get_corners(graph):
    return [
        node
        for node, neighbors in graph.items()
        if len(neighbors) == 2
    ]

def bfs_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances

def get_central_node(graph, corners, size):
    if len(corners) != 4:
        raise ValueError("Expected exactly four corners")

    target_distance = size - 1

    distances = [
        bfs_distances(graph, corner)
        for corner in corners
    ]

    candidates = [
        node
        for node in graph
        if all(
            distance[node] == target_distance
            for distance in distances
        )
    ]

    if len(candidates) != 1:
        raise ValueError(f"Expected one central node, found {len(candidates)}")

    return candidates[0]


def part_2(puzzle):    
    pass

def day_6(filename, first=True):

    with open(filename) as file:        
        puzzle = [line.rstrip('\n') for line in file]
        
        if first:
            return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day6 part 1: {day_6(arg, True)}')
        print(f'day6 part 2: {day_6(arg, False)}')