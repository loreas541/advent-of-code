
""" grid = [
    ['#', '.', '.', '#'],
    ['.', '#', '#', '.'],
    ['.', '#', '#', '.'],
    ['#', '.', '.', '#'],
] """


""" grid = [
    ['#', '.', '#', '.', '#'],
    ['.', '.', '.', '.', '.'],
    ['#', '.', '#', '.', '#'],
    ['.', '.', '.', '.', '.'],
    ['#', '.', '#', '.', '#'],
] """

""" grid = [
    ['#', '#', '#', '#', '#'],
    ['#', '#', '#', '#', '#'],
    ['#', '#', '#', '#', '#'],
    ['#', '#', '#', '#', '#'],
    ['#', '#', '#', '#', '#'],
] """

with open("AdventOfCode/day3_input.txt") as f:
    grid = f.read().splitlines()

size = len(grid)
squares = 0
row_count = 0
for row in grid:
    ind = [j for j, val in enumerate(row) if val == "#"]
    for i in range(len(ind)-1):
        for j in range(i+1, len(ind)):
            distance = ind[j] - ind[i]
            if distance + row_count > size-1:
                break
            if grid[distance+row_count][ind[i]] == "#" and grid[distance+row_count][ind[j]] == "#":
                squares += 1
    row_count += 1


print(squares)

    
        
        
