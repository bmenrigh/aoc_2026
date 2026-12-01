#!/usr/bin/env python

import sys

if len(sys.argv) > 1:
    fname = sys.argv[1]

nd = {} # number dict
with open(fname, 'r') as lines:
    for n in [int(l.rstrip()) for l in lines]:
       nd[n] = nd.get(n, 0) + 1

top3 = list(reversed(sorted(nd.items(), key=lambda i: i[1])))[-3:]

prod = 1
for n in [i[0] for i in top3]:
    prod *= n

print(f"Product: {prod}")
