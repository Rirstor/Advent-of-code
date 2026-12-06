from functools import cache
from collections import deque
from itertools import product
commands = list(map(lambda x : x.strip("[]") , open("day05/input").read().strip().split(" ")))
def f(c, value):
    if c[0] == "*":
        new_value = value * int(c[1])
    elif c[0] == "/":
        new_value = value // int(c[1])
    elif "->" in c:
        str_value = str(value)
        old, new = c[0],  c[-1]
        new_str = [new if c == old else c for c in str_value]
        new_value = int("".join(new_str))
    elif c == "oct":
        new_value = int(oct(value)[2:])
    elif c == "bksp":
        new_value = "".join(list(str(value))[:-1])
        new_value = 0 if len(new_value) == 0 else int(new_value)
    else:
        new_value = int(c[0]) if value == 0 else int(str(value) + c[0])

    return new_value

def bfs(start, depth):
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        v, d = queue.popleft()
        if d == depth:
            continue
        for c in commands:
            new_value = f(c, int(v))
            if len(str(new_value)) <= 4 and new_value not in seen:
                seen.add(new_value)
                queue.append((new_value, d + 1))
    return seen


#part1
print(sum(bfs(0, 3)))
print(sum(bfs(0, 100)))
