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
    #brute force O(n^2) time complexity
    total = 0
    
    #it is a square grid
    for i in range(len(grid)): #time complexity O(n)
        for j in range(len(grid[i])): #time complexity O(n)
            if grid[i][j] != '#':
                continue
            x = i
            y = j
            for k in range(j+1, len(grid[i])): #time complexity O(n)
                if grid[i][k] == '#':
                    y1 = k
                    y_difference = y1 - y
                    
                    new_x = y_difference + x
                    if new_x < len(grid):
                        if grid[new_x][y1] =='#' and grid[new_x][y] =='#':
                            total += 1
                    else:
                        break

    return total

if __name__ == '__main__':
    print(day3(sys.argv[1])) #argument 1 is the path to the input file
    