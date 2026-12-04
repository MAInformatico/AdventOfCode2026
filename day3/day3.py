import sys


def part_1(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    result = 0

    for row in range(rows):
        for col in range(cols):
            if matrix[row][col] == '#':
                for size in range(1, min(rows - row, cols - col)):
                    if (
                        matrix[row][col + size] == '#' and
                        matrix[row + size][col] == '#' and
                        matrix[row + size][col + size] == '#'
                        ):
                        result += 1

    return result




def part_2(matrix):    
    rows = len(matrix)
    cols = len(matrix[0])
    result = 0

    for row in range(rows):
        for col in range(cols):

            if matrix[row][col] != '#':
                continue

            for dr in range(-rows, rows):
                for dc in range(-cols, cols):

                    if dr == 0 and dc == 0:
                        continue

                    # Segundo vértice
                    r2 = row + dr
                    c2 = col + dc

                    # Tercer vértice (rotación de 90 grados)
                    r3 = row + dc
                    c3 = col - dr

                    # Cuarto vértice
                    r4 = row + dr + dc
                    c4 = col + dc - dr

                    points = [
                        (row, col),
                        (r2, c2),
                        (r3, c3),
                        (r4, c4)
                    ]

                    # Comprobar límites
                    if not all(
                        0 <= r < rows and 0 <= c < cols
                        for r, c in points
                    ):
                        continue

                    # Comprobar que los cuatro vértices son árboles
                    if all(matrix[r][c] == '#' for r, c in points):
                        result += 1

    return result // 4


def day_3(filename, first=True):

    with open(filename) as file:
        sequences = [line.rstrip('\n') for line in file]


    if first:
        return part_1(sequences)

    return part_2(sequences)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(f'day3 part 1: {day_3(arg, True)}')
        print(f'day3 part 2: {day_3(arg, False)}')