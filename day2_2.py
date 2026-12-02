#find new best color to jump to, updates the waypoint and return the length of the jump and the color jumped to
def find_new_best(ways):
    max = 0
    color = ""
    for i in letter_count.keys():        
        index = ways.find(i)
        if index > max:
            max = index
            color = i
    new_way = ways[max:] + ways[:max]
    return color, max, new_way

waypoints = "roygbv"
travel = open("day2_input.txt").read()

#make dictionary with colors and its respective counts, only non-zero values get added
letter_count = {}
for i in waypoints:
    if travel.count(i) != 0:
        letter_count[i] = travel.count(i)
print(letter_count)

#initial counts for the color red
steps = 6 * letter_count["r"]
letter_count.pop("r")

#update counts for leftover colors
for i in range(len(letter_count)):
    color, max, waypoints = find_new_best(waypoints)
    steps += max
    steps += 6 * (letter_count[color] - 1)
    letter_count.pop(color)

print(steps)