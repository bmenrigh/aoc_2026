#!/usr/bin/env python3

import sys

fname = 'sample.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]


seed = None
start = None
length = None
with open(fname, 'r') as lines:
    l = [l.rstrip() for l in lines]
    seed = l[0].split(" ")[1]
    start = int(l[1].split(" ")[2])
    length = int(l[2].split(" ")[2])

print(f"Got password of length {length} at {start} with seed {seed}")

text = list(seed)
n = 0
while len(text) < start + length:
    text += reversed(text[n:n * 2 + 1:])
    n += 1
    #print("".join(text))

print("".join(text[(start - 1):(start - 1) + length]))


