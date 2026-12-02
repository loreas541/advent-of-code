#infinite path of 6 colors roygbv, robot has defined travelpath how many steps does it take?
waypoints = "oygbv"

travel = open("day2_input.txt").read()
sum = 0
for i in travel:
    waypoints += "roygbv" 
    index = waypoints.find(i) + 1
    sum += index
    waypoints = waypoints[index:]

print(sum)

