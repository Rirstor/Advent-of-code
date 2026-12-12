from collections import defaultdict, deque
import sys
sys.setrecursionlimit(10000)
lines = list(map(lambda x : x.strip(), open("day09/input").readlines()))
positions = {(row +1j*col) : lines[row][col]  for row in range(len(lines)) for col in range(len(lines[row]))}
pipes = "F7LJ-|"
def propagate(pos, p):
    match p:
        case "F":
            return (pos+1j, pos +1)
        case "7":
            return (pos-1j, pos +1)
        case "L":
            return (pos-1, pos +1j)
        case "J":
            return (pos-1, pos -1j)
        case "-":
            return (pos -1j , pos+1j)
        case "|":
            return (pos +1, pos -1)
        case ".":
            return (pos, pos)
cost_tile = {"|" : 2, "-" : 3, "F" : 5, "7" : 7, "L": 11, "J" : 13, "." : 0, "#" : 0}
def cost(pos, p):
    return cost_tile[p] * (1 + pos.real + 1000 * pos.imag)
possibilities = dict()

def get_possibilities(positions):
    count = 1
    while count !=0:
        count = 0
        for pos in positions:
            adjacents = {pos + delta for delta in (-1,1,-1j, 1j)}
            from_adjacents = set()
            forbidden = set()
            for a in adjacents:
                if a in positions and positions[a] not in ".#":
                    new_pos = propagate(a, positions[a])
                    if pos in new_pos:
                        from_adjacents.add(a)
                    else:
                        forbidden.add(a)
            if positions[pos] == ".":
                candidates = list()
                for p in pipes:
                    mask = True
                    new_pos = propagate(pos, p)
                    v = [positions.get(x, None) for x in new_pos]
                    if any(x is None or x =="#" for x in v):
                        mask = False
                    y = set(from_adjacents) - set(new_pos)
                    fbd = forbidden.intersection(set(new_pos))
                    if len(y) >= 1 or len(fbd) >=1:
                        mask = False
                    if mask:
                        candidates.append(p)
                if len(candidates) == 1:
                    positions[pos] = candidates[0]
                    count += 1
                possibilities[pos] = candidates
    return positions, possibilities

positions, possibilities = get_possibilities(positions)

print(sum([cost(pos, p) for pos, p in positions.items()]))
# positions_check = set([i for i in positions if positions[i] != "#"])
# from itertools import combinations

while '.' in set(positions.values()):
    for p in positions:
        if positions[p] == ".":
            pp = possibilities[p]

            for ppp in pp:
                new_pos = propagate(p, ppp)
                queue = deque([(vv, p) for vv in new_pos])
                seen = {p, *new_pos}
                count = 1
                while queue and count < 10:
                    actual, previous = queue.popleft()
                    # possibilities_actual = possibilities[actual]
                    if positions[actual] == ".":
                        new_pos_pp = [propagate(actual, vv) for vv in possibilities[actual]]
                        new_pos_pp = [v for v in new_pos_pp if actual in v]
                        new_pos_pp = [vv for v in new_pos_pp for vv in v]
                        count +=1

                    else:
                        new_pos_pp = propagate(actual, positions[actual])
                    new_pos_pp = {vv for vv in new_pos_pp} - {previous}

                    for npp in new_pos_pp:
                        if npp not in seen:
                            queue.append((npp, actual))
                            seen.add(npp)
                        else:
                            count = 1e8
                if count >= 1e8:
                    print(f"Removing {ppp} at {p}")
                    possibilities[p].remove(ppp)
            if len(possibilities[p]) == 1:
                positions[p] = possibilities[p][0]
                positions , possibilities = get_possibilities(positions)
print(sum([cost(pos, p) for pos, p in positions.items()]))
