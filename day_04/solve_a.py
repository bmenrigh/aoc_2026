#!/usr/bin/env python

import sys

fname = 'sample.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]


def ins(bc):
    l = len(bc)
    for lseg in range(1, l + (l % 2) + 1):
        nseg = l // lseg
        if l % lseg > 0:
            nseg += 1

        #print(f"Trying {nseg} segments of length {lseg}")
        works = True
        for i in range(lseg):
            s = [bc[j] for j in range(i, l, lseg) if bc[j] != "?"]

            for x in s:
                if x != s[0]:
                    works = False
                    break

            if not works:
                break

        if works:
            return lseg

    return l


c = 0
with open(fname, 'r') as lines:
    for line in [l.rstrip() for l in lines]:
        i = ins(line)
        c += i
        #print(f"Needed {i} instructions for {line}")

print(c)
