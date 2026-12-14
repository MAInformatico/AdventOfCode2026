import sys
from collections import deque, defaultdict


DIRECTIONS = (
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
)


class Room:
    def __init__(self, name, recursive_map, mundane_map):
        self.name = name
        self.recursive_map = recursive_map
        self.mundane_map = mundane_map

        self.height = len(recursive_map)
        self.width = len(recursive_map[0])

        if any(len(row) != self.width for row in recursive_map):
            raise ValueError(
                f"Room {name}: recursive_map tiene anchuras incorrectas"
            )

        if any(len(row) != self.width for row in mundane_map):
            raise ValueError(
                f"Room {name}: mundane_map tiene anchuras incorrectas"
            )

        if len(mundane_map) != self.height:
            raise ValueError(
                f"Room {name}: alturas diferentes"
            )

    def _find_doors(self):
        doors = defaultdict(list)

        for c in range(self.width):
            if self.mundane_map[0][c] == ".":
                doors["N"].append((0, c))

            if self.mundane_map[-1][c] == ".":
                doors["S"].append((self.height - 1, c))

        for r in range(self.height):
            if self.mundane_map[r][0] == ".":
                doors["W"].append((r, 0))

            if self.mundane_map[r][-1] == ".":
                doors["E"].append((r, self.width - 1))

        return dict(doors)



class Workshop:
    SIDES = "UDLR"

    DELTAS = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1),
    }

    OPPOSITE = {
        "U": "D",
        "D": "U",
        "L": "R",
        "R": "L",
    }

    def __init__(self, rooms):
        self.rooms = rooms

        # distances[level][room + entry_side + exit_side]
        self.distances = []

    def _get_door(self, grid, side):
        height = len(grid)
        width = len(grid[0])

        if side == "U":
            cells = [(0, c) for c in range(width)]
        elif side == "D":
            cells = [(height - 1, c) for c in range(width)]
        elif side == "L":
            cells = [(r, 0) for r in range(height)]
        else:
            cells = [(r, width - 1) for r in range(height)]

        for r, c in cells:
            if grid[r][c] == ".":
                return (r, c)

        raise ValueError(f"No hay puerta en el lado {side}")

    def _mundane_distance(self, room, side, other_side):
        grid = room.mundane_map

        start = self._get_door(grid, side)
        goal = self._get_door(grid, other_side)

        queue = deque([(start, 0)])
        visited = {start}

        while queue:
            (r, c), distance = queue.popleft()

            if (r, c) == goal:
                return distance

            for dr, dc in self.DELTAS.values():
                nr = r + dr
                nc = c + dc

                if not (0 <= nr < len(grid)):
                    continue

                if not (0 <= nc < len(grid[0])):
                    continue

                if grid[nr][nc] != ".":
                    continue

                if (nr, nc) in visited:
                    continue

                visited.add((nr, nc))
                queue.append(((nr, nc), distance + 1))

        return -1

    def _on_side(self, r, c, height, width, side):
        if side == "U":
            return r == 0
        if side == "D":
            return r == height - 1
        if side == "L":
            return c == 0
        return c == width - 1

    def _recursive_distance(self, level, room, side, other_side):
        grid = room.recursive_map

        height = len(grid)
        width = len(grid[0])

        # Estado: (fila, columna, lado de entrada)
        distances = {}
        queue = deque()

        for r in range(height):
            for c in range(width):
                for entry_side in self.SIDES:
                    distances[(r, c, entry_side)] = float("inf")

                if self._on_side(r, c, height, width, side):
                    distances[(r, c, side)] = 0
                    queue.append((r, c, side))

        # Dijkstra: las distancias entre habitaciones
        # pueden ser mayores que uno.
        import heapq

        heap = []

        for r in range(height):
            for c in range(width):
                if self._on_side(r, c, height, width, side):
                    heapq.heappush(heap, (0, r, c, side))

        while heap:
            distance, r, c, entry_side = heapq.heappop(heap)

            if distance != distances[(r, c, entry_side)]:
                continue

            for direction in self.SIDES:
                if direction == entry_side:
                    continue

                dr, dc = self.DELTAS[direction]
                nr = r + dr
                nc = c + dc

                if not (0 <= nr < height and 0 <= nc < width):
                    continue

                child = grid[r][c]

                child_distance = self.distances[level - 1][
                    child + entry_side + direction
                ]

                if child_distance == -1:
                    continue

                new_distance = distance + 1 + child_distance

                new_entry = self.OPPOSITE[direction]
                state = (nr, nc, new_entry)

                if new_distance < distances[state]:
                    distances[state] = new_distance
                    heapq.heappush(
                        heap,
                        (new_distance, nr, nc, new_entry)
                    )

        # Llegada a cualquier habitación del lado de salida.
        best = float("inf")

        for r in range(height):
            for c in range(width):
                if not self._on_side(
                    r, c, height, width, other_side
                ):
                    continue

                child = grid[r][c]

                for entry_side in self.SIDES:
                    if entry_side == other_side:
                        continue

                    previous = distances[(r, c, entry_side)]

                    if previous == float("inf"):
                        continue

                    child_distance = self.distances[level - 1][
                        child + entry_side + other_side
                    ]

                    if child_distance == -1:
                        continue

                    best = min(
                        best,
                        previous + child_distance
                    )

        return -1 if best == float("inf") else best

    def solve(self, number_levels=8):
        # Nivel 0: distancias dentro de las habitaciones mundane.
        self.distances = [{}]

        for name, room in self.rooms.items():
            for i, side in enumerate(self.SIDES):
                for other_side in self.SIDES[i + 1:]:
                    distance = self._mundane_distance(
                        room, side, other_side
                    )

                    self.distances[0][name + side + other_side] = distance
                    self.distances[0][name + other_side + side] = distance

        # Niveles recursivos.
        for level in range(1, number_levels + 2):
            current = {}

            # Necesitamos que _recursive_distance consulte
            # el nivel anterior.
            self.distances.append(current)

            for name, room in self.rooms.items():
                for i, side in enumerate(self.SIDES):
                    for other_side in self.SIDES[i + 1:]:
                        distance = self._recursive_distance(
                            level, room, side, other_side
                        )

                        current[name + side + other_side] = distance
                        current[name + other_side + side] = distance

        return self.distances[number_levels + 1]["TLR"]




def parse_puzzle(puzzle):
    rooms = {}
    lines = [line.strip() for line in puzzle]

    i = 0

    while i < len(lines):
        if not lines[i]:
            i += 1
            continue

        header = lines[i]

        if not header.startswith("Room "):
            raise ValueError(f"Encabezado incorrecto: {header}")

        name = header.split('"')[1]
        i += 1

        # Saltar líneas vacías
        while i < len(lines) and not lines[i]:
            i += 1

        # Mapa recursivo: 19 filas
        recursive_map = lines[i:i + 19]
        i += 19

        # Saltar líneas vacías
        while i < len(lines) and not lines[i]:
            i += 1

        # Mapa mundano: 19 filas
        mundane_map = lines[i:i + 19]
        i += 19

        if len(recursive_map) != 19 or len(mundane_map) != 19:
            raise ValueError(
                f"Room {name}: mapas incompletos. "
                f"Recursive={len(recursive_map)}, "
                f"Mundane={len(mundane_map)}"
            )

        rooms[name] = Room(
            name,
            recursive_map,
            mundane_map
        )

    return rooms


def part_1(puzzle):
    rooms = parse_puzzle(puzzle)
    workshop = Workshop(rooms)
    return workshop.solve(number_levels=8)



def part_2(puzzle):
    pass


def day_12(filename, first=True):

    with open(filename) as file:
        puzzle = file.read().strip().splitlines()

    if first:
        return part_1(puzzle)

    return part_2(puzzle)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day12 part 1: {day_12(arg, True)}')
        print(f'day12 part 2: {day_12(arg, False)}')