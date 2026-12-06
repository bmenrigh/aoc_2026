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

corners = [x for x in edges if len(edges[x]) == 2]

count = len(edges.keys())
side = round(math.sqrt(count))

if side * side != count:
    raise ValueError(f"edge count of {count} may not be perfect square")

if side % 2 != 1:
    raise ValueError(f"side length of {side} is not odd")

#print(f"Total edges: {count} in {side}x{side} grid")
#print(f"Corners: {corners}")


center_dist = (side - 1)


def find_all_at_dist(v, d):
    visited = set()
    l_cur = [v]
    l_next = []
    for i in range(d):
        for x in l_cur:
            visited.add(x)
            for y in edges[x]:
                if not y in visited:
                    visited.add(y)
                    l_next.append(y)

        l_cur = l_next
        l_next = []

    return set(l_cur)

c_sets = [find_all_at_dist(v, center_dist) for v in corners]

mid = c_sets[0].intersection(c_sets[1].intersection(c_sets[2].intersection(c_sets[3])))

#print(c_sets[0])
print(list(mid)[0])
