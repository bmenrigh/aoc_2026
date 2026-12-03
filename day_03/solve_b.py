#!/usr/bin/env python

import sys

fname = 'sample_b.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]

grid = []
with open(fname, 'r') as lines:
    for line in [l.rstrip() for l in lines]:
        grid.append(list(line))

w = len(grid[0])
h = len(grid)


def print_square(sq, h, w):

    blank = []
    for y in range(0, h):
        blank.append(["." for x in range(0, w)])

    blank[sq[0]][sq[1]] = "A"
    blank[sq[2]][sq[3]] = "B"
    blank[sq[4]][sq[5]] = "C"
    blank[sq[6]][sq[7]] = "D"

    print("")
    for y in range(0, h):
        print("".join(blank[y]))
    print("")


#print(f"width: {w}, height: {h}")
count = 0
for y1 in range(0, h):
    for x1 in range(0, w):
        if grid[y1][x1] != "#":
            continue
        for sy in range(0 - y1, (h - 1) - y1):
            for sx in range(1, (w - sy) - x1):

                if x1 + sx + sy >= w or x1 + sx - sy >= w:
                    break

                if y1 + sx + sy >= h:
                    break

                # top left corner
                a_y = y1
                a_x = x1

                # Top right corner
                b_y = a_y + sy
                b_x = a_x + sx

                # Bottom right corner
                c_y = b_y + sx
                c_x = b_x - sy

                # Bottom left corner
                d_y = c_y - sy
                d_x = c_x - sx


                if b_x == d_x and b_y > d_y:
                    continue

                if a_x > d_x:
                    continue

                #if a_y + sx != d_y or a_x - sy != d_x:
                 #   print(f"failed ({a_y}, {a_x}), ({b_y}, {b_x}), ({c_y}, {c_x}), ({d_y}, {d_x})")

                if any([a_y < 0, b_y < 0, c_y < 0, d_y < 0]):
                    continue
                if any([a_y >= h, b_y >= h, c_y >= h, d_y >= h]):
                    continue
                if any([a_x < 0, b_x < 0, c_x < 0, d_x < 0]):
                    continue
                if any([a_x >= w, b_x >= w, c_x >= w, d_x >= w]):
                    continue

                #print(f"checking ({a_y}, {a_x}), ({b_y}, {b_x}), ({c_y}, {c_x}), ({d_y}, {d_x})")
                if all([grid[a_y][a_x] == "#", grid[b_y][b_x] == "#", grid[c_y][c_x] == "#", grid[d_y][d_x] == "#"]):
                    #print(f"found ({a_y}, {a_x}), ({b_y}, {b_x}), ({c_y}, {c_x}), ({d_y}, {d_x})")
                    #print_square([a_y, a_x, b_y, b_x, c_y, c_x, d_y, d_x], h, w)
                    count += 1

print(count)
