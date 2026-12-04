from itertools import zip_longest
barcodes = list(map(lambda x : x.strip("\n"), open("day04/input").readlines()))

def h(barcode):
    for l in range(1, len(barcode) +1 ):
        cols = [barcode[i : i+l] for i in range(0, len(barcode), l)]
        if all(len(set(c) - {"?"})<=1 for c in zip_longest(*cols, fillvalue="?")):
            return l
    return len(barcode)

h(barcodes[1])
print(sum([h(b) for b in barcodes]))
# part2
new_barcode = "".join(barcodes)
print(h(new_barcode))
print(1)
