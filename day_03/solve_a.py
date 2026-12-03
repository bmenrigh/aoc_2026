#!/usr/bin/env python

import sys

fname = 'sample.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]

grid = []
with open(fname, 'r') as lines:
    for line in [l.rstrip() for l in lines]:
        grid.append(list(line))

w = len(grid[0])
h = len(grid)


count = 0
# for y1 in range(0, h - 1):
#     for x1 in range(0, w - 1):
#         for y2 in range(y1 + 1, h):
#             for x2 in range(x1 + 1, w):

#                 if all([grid[y1][x1] == "#", grid[y2][x2] == "#", grid[y1][x2] == "#", grid[y2][x1] == "#"]):

#                     # All the lines between them must not be #
#                     top = all([grid[y1][i] == "." for i in range(x1 + 1, x2)])
#                     bottom = all([grid[y2][i] == "." for i in range(x1 + 1, x2)])
#                     left = all([grid[i][x1] == "." for i in range(y1 + 1, y2)])
#                     right = all([grid[i][x2] == "." for i in range(y1 + 1, y2)])

#                     if all([top, bottom, left, right]):
#                         count += 1

# print(count)

for s in range(1, min(w,h)):
    for y1 in range(0, h - s):
        for x1 in range(0, w - s):
            y2 = y1 + s
            x2 = x1 + s

            if all([grid[y1][x1] == "#", grid[y2][x2] == "#", grid[y1][x2] == "#", grid[y2][x1] == "#"]):
                count += 1

print(count)
