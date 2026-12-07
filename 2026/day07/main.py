from z3 import Solver, FreshReal
ins = list(map(lambda x : x.strip(), open("day07/input").readlines()))
positions, to_process, shovel  = dict(), dict(), list()
solver = Solver()
ops = dict()

def get_var(var):
    if var not in ops:
        ops[var] = (FreshReal(), FreshReal())
    return ops[var]


def parse(line):
    if "at" in line:
        key = line.split(" ")[0]
        col, row = line.split(" ")[-1].split(",")
        v = get_var(key)
        solver.add(v[0] == col, v[1] == row)
        # positions[key] = int(col) +1j*int(row)
    elif "from" in line:
        target = line.split(" ")[0]
        key = line.split(" ")[-1]

        offsets = [x for x in line.split(" ") if ',' in x][0]
        offsets1, offsets2 = offsets.split(",")
        # to_process[target] = (key, int(offsets1) +1j *int(offsets2))

        v = get_var(key)
        new_v = (v[0] + int(offsets1), v[1] + int(offsets2))
        n = get_var(target)
        solver.add(n[0] == new_v[0], n[1] == new_v[1])

    elif "between" in line:
        target = line.split(" ")[0]

        v = line.split(" ")
        x1, x2 = v[-3], v[-1]

        ar, ai = get_var(x1)
        br, bi = get_var(x2)

        new_v = get_var(target)

        solver.add(new_v[0] == (ar + br)/2, new_v[1] == (ai +bi)/2)

[parse(l) for l in ins]
solver.check()
model = solver.model()
for name in ("SHOVEL", "X"):
    values = [model[coord] for coord in ops[name]]
    print(",".join(map(str, values)))
print(1)

