import re
import numpy as np

"""
The whole puzzles can be seen as a multitude of linear equations
matrices are a good fit for finding solutions for this kind of problem
"""
operators = ["at", "between", "from"]

def find_operator(line):
    for operator in operators:
        if operator in line:
            return operator

def fromfunc(line):
    letter = line.split("from")[1].split()[0]
    offset = [int(n) for n in re.findall(r"-?\d+", line)]
    return letter, offset

def between(line):
    part2 = line.split("between")[1]
    letters = part2.split("and")
    return letters[0].strip(), letters[1].strip()

def fill_matrices(puzzle, A, B):
    for i, line in enumerate(puzzle):
        loc = line.split()[0]
        op = find_operator(line)

        if op == "at":
            coords = [int(n) for n in re.findall(r"-?\d+", line)]
            A[i, ids[loc]] = 1
            B[i] = coords
        elif op == "from":
            letter, offset = fromfunc(line)
            A[i, ids[loc]] = 1
            A[i, ids[letter]] = -1
            B[i] = offset
        elif op == "between":
            a, b = between(line)
            A[i, ids[loc]] = 2
            A[i, ids[a]] = -1
            A[i, ids[b]] = -1


with open("day7_input.txt") as f:
    puzzle = f.read().splitlines()

locations = []
for line in puzzle:
    for word in re.findall(r"[A-Z]+", line):
        locations.append(word)
locations = sorted(set(locations))

ids = {}
for i, loc in enumerate(locations):
    ids[loc] = i

#exploration tell us that the matrix has more variables than equations, so 
#it doesn't have an exact solution, however some variables might still be solved
print(len(puzzle))
print(len(ids))

#matrix holding the variables and the equations
A = np.zeros((len(puzzle), len(locations)))
#matrix holding the solution coordinates for each equation
B = np.zeros((len(puzzle), 2)) 
fill_matrices(puzzle, A, B)

"""
I did not know how to solve an underdetermined matrix, so everything below
was AI-assisted
"""
# Because there are infinite solution, the one with the smalles deviation gets picked
#X is the solution matrix
sol, *_ = np.linalg.lstsq(A, B)
#if X is solvable it should print the right number
print(sol[ids["X"]])