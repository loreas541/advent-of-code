import networkx as nx

G = nx.Graph()
def add_node_line(graph, line):
    parts = line.split("-")
    node1 = parts[0]
    endnodes = parts[1].split(",")
    for node in endnodes:
        graph.add_edge(node1, node)

with open("day6_input.txt") as f:
    lines = f.read().splitlines()

for line in lines:
    add_node_line(G, line)

print(nx.center(G))