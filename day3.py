import sys

def convert_to_grid(file_path):
    grid = []
    with open(file_path, "r") as file:
        for line in file:
            row = []
            for char in line.strip():
                row.append(char)
            grid.append(row)
    return grid

def day3(grid):
    grid = convert_to_grid(grid)
    total = 0
    trees = set()

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '#':
                trees.add((i, j))

    for (x, y) in trees:
        for (x1, y1) in trees:
            # Only consider top-left to bottom-right diagonals
            if x >= x1 or y >= y1:
                continue

            if x1 - x != y1 - y:
                continue

            if (x, y1) in trees and (x1, y) in trees:
                total += 1

    return total

if __name__ == '__main__':
    print(day3(sys.argv[1]))