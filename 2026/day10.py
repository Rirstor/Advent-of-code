import heapq
from collections import defaultdict, deque
from functools import cache
from itertools import count

regions = open("input").read().split("\n\n")
regions = [r.split("\n") for r in regions]
instructions = {"R": 1j, "L": -1j, "U": -1, "D": 1}
data = list()
for r in regions:
    ps = defaultdict(lambda: tuple())

    for line in range(len(r)):
        for col in range(len(r[line])):
            ps[r[line][col]] += (line + 1j * col,)
    # [ps["."].add(x) for x in ps["@"]]
    ps["."] += ps["@"]
    ps["."] += ps["S"]
    data.append(ps)


@cache
def dfs(start, targets, candidates):

    seen = {start}
    queue = deque([(start, 0)])

    directions = [-1, 1, -1j, 1j]

    while queue:
        pos, depth = queue.popleft()

        for d in directions:
            new_pos = pos + d
            if new_pos in targets:
                return depth + 1
            if new_pos in candidates and new_pos not in seen:
                queue.append((new_pos, depth + 1))
                seen.add(new_pos)
    print(1)


values = list()
for d in data:
    tmp = list()
    for start in d["@"]:
        x = dfs(start, d["S"], d["."])
        tmp.append(x)
    values.append(tmp)
res = 1
for v in values:
    res *= sum(v)
print(res)
# part 2


def h(pos, targets, candidates):

    cost = [dfs(p, targets, candidates) for p in pos]
    return max(cost)


def dfs2(starts, targets, grid, cost):
    # queue = deque([(tuple(starts), "", cost)])
    queue = [(cost, 0, 0, "", tuple(starts))]
    counter = count()
    scores = defaultdict(lambda: 1e10)

    while queue:
        cst_actual, depth, _, seq, actual = heapq.heappop(queue)
        for d in instructions:
            new_seq = seq + d
            new_pos = tuple(p + instructions[d] for p in actual)

            new_p_updated = tuple(
                new_pos[i] if new_pos[i] in grid["."] else actual[i]
                for i in range(len(new_pos))
            )
            new_cost = h(new_p_updated, targets, grid["."])
            if new_p_updated == targets:
                return len(new_seq)

            if (np := depth + 1) < scores[new_p_updated]:
                scores[new_p_updated] = np
                heapq.heappush(
                    queue,
                    (new_cost + np, np, next(counter), new_seq, new_p_updated),
                )


for cost, r in zip(values, data):
    x = dfs2(r["@"], r["S"], r, max(cost))
    print(x)
