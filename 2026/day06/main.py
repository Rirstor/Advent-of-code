import networkx as nx
from collections import deque
from functools import reduce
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
def in_circle(r1, r2, center1, center2):
    return (abs(center1.real - center2.real) + abs(center1.imag - center2.imag))<= (r1 + r2)

def bfs(start, limit, centers, radiuses):
    queue = deque([(start, None, 0)])
    seen = {(start, None)}
    res = set()
    while queue:
        c, p, d = queue.popleft()
        # for orientation in orientations - set([forbidden_rotations.get(p, "0")]):
        for orientation in orientations - set([forbidden_rotations.get(p, "0")]):
            new_c = c + orientation
            new_depth = d + 1
            if new_c not in seen and all(in_circle(limit - new_depth, r, new_c, c) for c, r in zip(centers.values(), radiuses)):
                seen.add(new_c)
                if new_depth < limit:
                    queue.append((new_c, orientation, new_depth))
                elif new_depth >= limit:
                    res.add(new_c)
    return res
dict_tested_orientations = dict()
center = nx.center(G)[0]
print(center)
corners = [n for n in G.nodes if G.degree[n] == 2]
centers = [47 + 30j, 29 + 59j, 56 + 35j]
centers = {"1" : 47 +30j, "2" : 29 + 59j, "3" : 56 + 35j}

def triangulate(target, centers):
    paths = [nx.shortest_path(G, source=i, target=target) for i in centers.keys()]
    radiuses = [len(p) - 1 for p in paths]
    values = [bfs(c, r, centers, radiuses) for c, r in zip(centers.values(), radiuses)]
    res = reduce(lambda x, y: x.intersection(y), values)
    return res
for id_n,n in enumerate(G.nodes):
    res = triangulate("2026", centers)
    if len(res) <=1:
        print(res, n, len(center))
        break
    else:
        res = triangulate(n, centers)
        if len(res) <= 1:
            centers[n] = list(res)[0]



