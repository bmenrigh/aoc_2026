#!/usr/bin/env python

import sys
import math

fname = 'sample.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]


edges = {}

def parse_line(line):
    dash = line.index("-")

    a = line[:dash]
    li = line[dash + 1:].split(",")

    if not a in edges:
        edges[a] = set()

    for x in li:
        if not x in edges:
            edges[x] = set()

        edges[a].add(x)
        edges[x].add(a)

with open(fname, 'r') as lines:
    for line in [l.rstrip() for l in lines]:
        parse_line(line)


#print(edges)



count = len(edges.keys())
side = round(math.sqrt(count))

if side * side != count:
    raise ValueError(f"edge count of {count} may not be perfect square")

if side % 2 != 1:
    raise ValueError(f"side length of {side} is not odd")

#print(f"Total edges: {count} in {side}x{side} grid")
#print(f"Corners: {corners}")


#center_dist = (side - 1)


def dist_a_b(a, b):

    if a == b:
        return 0

    visited = set()
    l_cur = [a]
    l_next = []

    d = 0
    while True:
        for x in l_cur:
            visited.add(x)
            for y in edges[x]:
                if not y in visited:
                    visited.add(y)
                    l_next.append(y)

        d += 1
        if b in l_next:
            return d

        l_cur = l_next
        l_next = []


def dist_coords(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def solve_for_coords(v, coords, labels):
    dists_v = [dist_a_b(v, a) for a in labels]

    min_i = 0
    for i in range(1, len(dists_v)):
        if dists_v[i] < dists_v[min_i]:
            min_i = i

    labels[0], labels[min_i] = labels[min_i], labels[0]
    coords[0], coords[min_i] = coords[min_i], coords[0]
    dists_v[0], dists_v[min_i] = dists_v[min_i], dists_v[0]

    solutions = []
    for xo in range(dists_v[0] + 1):
        yo = dists_v[0] - xo
        for xs in [1, -1]:
            for ys in [1, -1]:
                nxo = xo * xs
                nyo = yo * ys

                nc = (coords[0][0] + nxo, coords[0][1] + nyo)

                for i in range(1, len(dists_v)):
                    if dist_coords(nc, coords[i]) != dists_v[i]:
                        break
                else:
                    solutions.append(nc)

                #print(f"Distance to 1: {to_1}, distance to 2: {to_2}")
                #print(nc)
                #sys.exit(0)

    return solutions


# First we're going to figure out two adjacent corners
corners = [x for x in edges if len(edges[x]) == 2]

adj_c = 1
if dist_a_b(corners[0], corners[1]) != side - 1:
    adj_c = 2


labels = ["1", "2", "3"]
coords_123 = [(47,30), (29,59), (56,35)]

# Now figure out all the coord solutions for c1 and c2
sols_c1 = solve_for_coords(corners[0], coords_123, labels)
sols_c2 = solve_for_coords(corners[adj_c], coords_123, labels)

# The correct coords for c1 and c2 are the pair at the correct distance
corners_coords = []
for c in sols_c1:
    nc = (c[0] - (side - 1), c[1])
    if nc in sols_c2:
        corners_coords = [c, nc]
        break

    nc = (c[0] + (side - 1), c[1])
    if nc in sols_c2:
        corners_coords = [c, nc]
        break

    nc = (c[0], c[1] - (side - 1))
    if nc in sols_c2:
        corners_coords = [c, nc]
        break

    nc = (c[0], c[1] + (side - 1))
    if nc in sols_c2:
        corners_coords = [c, nc]
        break

#print(f"Corner coordinates: {corners_coords}")

# using a pair of corners always constrains the solution to a vertical / horizontal line and the other coordinate
# selects which of the two points on the line is the true solution
sols = solve_for_coords("2026", corners_coords + [coords_123[0]], [corners[0], corners[adj_c], labels[0]])

print(f"{sols[0][0]},{sols[0][1]}")
