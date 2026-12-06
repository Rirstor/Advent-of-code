import networkx as nx
from collections import deque
connections = list(map(lambda x : (x[0], x[1].split(",")), list(map(lambda x: x.strip("\n").split("-"), open("day06/input").readlines()))))

G = nx.Graph()
for y in connections:
    c,v = y
    edges = [(c, elt) for elt in v]
    G.add_edges_from(edges)
print(1)
# part 1
orientations = {-1,1,-1j, 1j}
forbidden_rotations = {-1 : 1, 1 : -1, -1j : 1j, 1j : -1j}
centers = [47 + 30j, 29 + 59j, 56 + 35j]
paths = [nx.shortest_path(G, source=i, target="2026") for i in ["1", "2", "3"]]
radiuses = [len(p)-1 for p in paths]

def in_circle(r1, r2, center1, center2):
    return (center1.real - center2.real)**2 + (center1.imag - center2.imag)**2<= (r1 + r2)**2

def bfs(start, limit):
    print(start, limit)
    queue = deque([(start, None, 0)])
    seen = {(start, None)}
    res = set()
    while queue:
        c, p, d = queue.popleft()
        # for orientation in orientations - set([forbidden_rotations.get(p, "0")]):
        for orientation in orientations - set([forbidden_rotations.get(p, "0")]):

            new_c = c + orientation
            new_depth = d + 1
            if new_c not in seen and all(in_circle(limit - new_depth, r, new_c, c) for c, r in zip(centers, radiuses)):
                seen.add(new_c)
                if new_depth < limit:
                    queue.append((new_c, orientation, new_depth))
                elif new_depth >= limit:
                    res.add(new_c)
    return res
dict_tested_orientations = dict()
print(nx.center(G))

values = [bfs(c, r) for c,r in zip(centers, radiuses)]
x = (values[0].intersection(values[1])).intersection(values[2])
# ff
print(list(x)[-1])

