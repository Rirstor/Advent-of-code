import numpy as np
trees = open("day3/input").readlines()
row, col = len(trees), len(trees[0])
tree_pos = [row + col *1j for row, line in enumerate(trees) for col, elt in enumerate(line) if trees[row][col] == "#"]
t_set = set(tree_pos)
trees_explored = list()
count1, count2 = 0, 0
for id_tree, tree in enumerate(tree_pos):
    row_tree, col_tree = tree.real, tree.imag
    for r in range(1, row):
        for rot in range(0, r):
            tree2 = (row_tree + rot) +1j * (r + col_tree - rot)
            tree3 = (row_tree + r - rot) + 1j * (col_tree - rot)
            if tree2 in t_set and tree3 in t_set:
                mid_point = (tree2 + tree3) / 2
                tree4 = 2 * mid_point - tree
                if tree4 in t_set:
                    if rot == 0:
                        count1 += 1
                    count2 += 1
print(count1, count2)
