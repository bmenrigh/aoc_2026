#!/usr/bin/env python3

import sys
import math

fname = 'sample.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]


seed = None
start = None
length = None
with open(fname, 'r') as lines:
    l = [l.rstrip() for l in lines]
    seed = l[0].split(" ")[1]
    start = int(l[1].split(" ")[2]) + 100000000000000
    length = int(l[2].split(" ")[2])

#print(f"Got password of length {length} at {start} with seed {seed}")


def tri(k):
    return math.ceil((math.sqrt(8 * k + 1) - 1) / 2)


def descend(n):
    if n <= len(seed):
        return n

    steps = tri(n - len(seed))
    #print(f"needed {steps} steps")

    o = (n - len(seed)) - (steps * (steps - 1) // 2)
    nn = 2 * steps - o

    return descend(nn)


passwd = "".join([seed[descend(n) - 1] for n in range(start, start + length)])
print(passwd)
