from math import floor

import numpy as np

seed, start, length = list(
    map(lambda x: x.split(":")[-1].strip(), open("input").readlines())
)


def g(pos, seed):
    while pos > (len(seed) - 1):
        step = floor((-1 + np.sqrt(1 + 4 * 2 * (pos - len(seed)))) / 2)
        stop = 2 * step
        offset = pos - step * (step + 1) / 2 - len(seed)
        pos = stop - offset
    return seed[int(pos)]



for offset in (0, 1e14):
    print(
        "".join(
            [
                g(i-1, seed)
                for i in range(
                    int(start) + int(offset), int(start) + int(length) + int(offset)
                )
            ]
        )
    )
