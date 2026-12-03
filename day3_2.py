'''
evaluate all combinations of # coordinates. a is your first coordinate b your second. Then rotate the points and see if you have a # there. top and right edge of the same square will find a matching # 
Since you don't want a double count divide final number by 2

0 -------- 0
            |
            |
            |
0           0
'''

def find_coordinates(grid):
    coordinates = []
    for row, line in enumerate(grid):
        for col, char in enumerate(line):
            if (char == "#"):
                coordinates.append([row,col])
    return coordinates


""" grid = [
    ['.', '#', '.', '.', '.'],
    ['.', '.', '.', '.', '#'],
    ['.', '.', '.', '.', '.'],
    ['#', '.', '.', '.', '.'],
    ['.', '.', '.', '#', '.'],
] """


with open("AdventOfCode/day3_input.txt") as f:
    grid = f.read().splitlines()

#convert # coordinate to list of coordinates
coordinates = find_coordinates(grid)
co_size = len(coordinates)
squares = 0
for i in range(co_size -1):
    for j in range(i+1, co_size):        
        ax, ay = coordinates[i]
        bx, by = coordinates[j]

        dy = by - ay
        dx = bx - ax

        c = [ax + dy, ay - dx] 
        d = [bx + dy, by - dx]

        if c in coordinates and d in coordinates:
            squares += 1

print(squares//2)
        
