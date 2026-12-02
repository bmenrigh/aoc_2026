#!/usr/bin/env python

import sys

s = 'roygbv'
l = len(s)

i = 'vvvvvv'

def skip(inp):
    o = 0;
    for c in inp:
        mi = o % l
        ni = o // l

        ci = s.index(c)

        if mi < ci:
            o += ci - mi
        else:
            o += (ci + l) - mi

    return o


with open(sys.argv[1], 'r') as lines:
    for line in [l.rstrip() for l in lines]:
        #print(line)
        print(skip(line))
