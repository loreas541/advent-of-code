import networkx as nx
import numpy as np

"""
We start from a network that forms a square, based on this information we can find the corners by looking for edges with 2 edges. 2 of these corners can be used to
pinpoint the location of an id by finding the shortest path between this id and the 2 corners. We do this for 3 ids and calculate the coordinates on an original grid 
where top left is coordinate (0,0). Then the rotation and translation to get to the unknown grid needs to be calculated
"""
def find_id(size, tldist, trdist):
    grid = np.zeros((size,size))
    for i in range(size):
        for j in range(size):
            if i + j == tldist-1 and abs(0-i) + abs(size-1-j) == trdist-1:  
                grid[i][j] = 1
                return (i,j)
            
def find_id_coords(id):
    path1 = nx.shortest_path(G, source="691", target=id)
    path2 = nx.shortest_path(G, source="900", target=id)
    return find_id(square_width, len(path1), len(path2))
    
def add_node_line(graph, line):
    parts = line.split("-")
    node1 = parts[0]
    endnodes = parts[1].split(",")
    for node in endnodes:
        graph.add_edge(node1, node)

def rotate_cw(row, col, grid_size):
    return col, grid_size - 1 - row

#making the graph
G = nx.Graph()

with open("day6_input.txt") as f:
    lines = f.read().splitlines()

for line in lines:
    add_node_line(G, line)

#find network metrics, use first 2 corners id=691 and id=900 of square to find ids in the grid
corners = [n for n in G if G.degree(n) == 2]
node_amount = G.number_of_nodes()
square_width = int(node_amount ** 0.5)

ids = ["1", "2", "3"]
for id in ids:
    x, y = find_id_coords(id)
    print(f"original id {id}: {(x, y)}")
    xnew, ynew = rotate_cw(x, y, square_width)
    print(f"new id {id}: {(xnew, ynew)}")

#when you calculate the differences between the points on the final grid you get <1-2> -> (18,-29) <2-3> -> (-27,24), <1-3> (-9,-5). When you draw this triangle id=2 is pointing top-right
#if we calculate this on the current grid we have (29,18), (-24, -27) and (5,-9) respectively id=2 it pointing top-left
#so we need to rotate our grid once clockwards

#now calculate the translation of the final grid, for id 1 we have (27,4) and we need to get to (47, 30) which gives us a (20,26) ofsset
#now we can do every analysis again on id 2026

id_2026 = "2026"
x2026, y2026 = find_id_coords(id_2026)
x2026n, y2026n = rotate_cw(x2026, y2026, square_width)
print(x2026n + 20, y2026n + 26)








