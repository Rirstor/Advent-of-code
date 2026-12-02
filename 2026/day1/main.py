inputs = list(map(int, [elt for elt in open("input").readlines()]))

dct = {key : inputs.count(key) for key in set(inputs)}
dct_sorted = dict(sorted(dct.items(), key=lambda item: -item[1]))
values = list(dct_sorted.keys())[:3]

print(values[0] * values[1] * values[2])

values = list(dct_sorted.keys())[-3:]

print(values[0] * values[1] * values[2])
