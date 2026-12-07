import re
operators = ["at", "between", "from"]
def find_line(lines, letter):
    prefix = letter + " "
    for line in lines:
        if line.startswith(prefix):
            return line
        
def find_operator(line):
    for operator in operators:
        if operator in line:
            return operator

def between(line):
    part2 = line.split("between")[1]
    letters = part2.split("and")
    return letters[0].strip(), letters[1].strip()

def fromfunc(line):
    letter = line.split("from")[1].split()[0]
    offset = [int(n) for n in re.findall(r"-?\d+", line)]
    return letter, offset

def atfunc(line):
    coords = [int(n) for n in re.findall(r"-?\d+", line)]
    return coords

def find_coord(line):
    op = find_operator(line)
    if op == "between":
        a,b = between(line)
        new_lineA = find_line(puzzle, a)
        new_lineB = find_line(puzzle, b)

        coord_a = find_coord(new_lineA)
        coord_b = find_coord(new_lineB)
        return [(x + y) / 2 for x, y in zip(coord_a, coord_b)]
    if op == "from":
        letter, off = fromfunc(line)
        new_lineC = find_line(puzzle, letter)
        coord = [x + o for x, o in zip(find_coord(new_lineC), off)]
        return coord
    if op == "at":
        coord = atfunc(line)
        return coord

with open("day7_input.txt") as f:
    puzzle = f.read().splitlines()

shovel_line = find_line(puzzle, "SHOVEL")
print(find_coord(shovel_line))