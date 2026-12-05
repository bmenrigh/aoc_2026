#!/usr/bin/env python

import sys

fname = 'sample.txt'

if len(sys.argv) > 1:
    fname = sys.argv[1]


def app(a, x):
    if x == 0:
        return int(a)
    else:
        return int(str(x) + a)

def mul(n, x):
    return x * n

def div(n, x):
    return x // n

def rep(a, b, x):
    return int(str(x).replace(a, b))

def to_oct(x):
    return int(f"{x:o}")

def bks(x):
    if x < 10:
        return 0
    else:
        return int(str(x)[:-1])

def op_to_func(op):

    # pure number
    if op[2] == "]":
        a = op[1]
        def op_app(x):
            nonlocal a
            return app(a, x)

        return op_app

    if op[1] == "*":
        n = int(op[2])
        def op_mul(x):
            nonlocal n
            return mul(n, x)

        return op_mul

    if op[1] == "/":
        n = int(op[2])
        def op_div(x):
            nonlocal n
            return div(n, x)

        return op_div

    if op == "[oct]":
        return to_oct

    if op == "[bksp]":
        return bks

    if op[2:4] == "->":
        a = op[1]
        b = op[4]
        def op_rep(x):
            nonlocal a
            nonlocal b
            return rep(a, b, x)

        return op_rep

    raise ValueError(f"Got unrecognized op: {op}")


oplist = []
with open(fname, 'r') as lines:
    for line in [l.rstrip() for l in lines]:
        oplist = [op_to_func(op) for op in line.split(" ")]


vals = set()
for f in oplist:
    for g in oplist:
        for h in oplist:
            vals.add(f(g(h(0))))


print(sum(vals))
