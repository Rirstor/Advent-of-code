from collections import Counter

program = open("input_day2").readlines()[0]
pattern = "roygbv"
distance, pos = 0, 0
for wp in program:
    new_pos = pattern.index(wp)
    if new_pos <= pos:
        distance += len(pattern) - pos + new_pos
    else:
        distance += new_pos - pos
    pos = new_pos
print(distance)

dct = Counter(program)
print(1)
res = dct["r"] * 6 + 5 * 5 + sum([(dct[wp] - 1) * 6 for wp in set(pattern) - {"r"}])
print(res)
