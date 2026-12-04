#!/usr/bin/env python

import sys

fname = 'sample_b.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]

hashes = {}
h = 0
w = 0
with open(fname, 'r') as lines:
    y = 0
    for line in [l.rstrip() for l in lines]:
        w = len(line)
        for x in range(w):
            if line[x] == '#':
                hashes[(y, x)] = '#'
        y += 1
    h = y

#print(hashes)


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
for a in hashes.keys():
    for b in [x for x in hashes.keys() if x[1] > a[1]]:

        sy = b[0] - a[0]
        sx = b[1] - a[1]

        c = (b[0] + sx, b[1] - sy)
        d = (c[0] - sy, c[1] - sx)

        if not c in hashes:
            continue

        if not d in hashes:
            continue

        if b[1] == d[1] and b[0] > d[0]:
            continue

        if a[1] > d[1]:
            continue

        #print(f"checking ({a_y}, {a_x}), ({b_y}, {b_x}), ({c_y}, {c_x}), ({d_y}, {d_x})")
        #print(f"found ({a_y}, {a_x}), ({b_y}, {b_x}), ({c_y}, {c_x}), ({d_y}, {d_x})")
        #print_square([a_y, a_x, b_y, b_x, c_y, c_x, d_y, d_x], h, w)
        count += 1

print(count)
