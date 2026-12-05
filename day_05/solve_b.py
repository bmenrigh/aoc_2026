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
            y = app(a, x)
            if y > 9999:
                return x
            else:
                return y

        return op_app

    if op[1] == "*":
        n = int(op[2])
        def op_mul(x):
            nonlocal n
            y= mul(n, x)
            if y > 9999:
                return x
            else:
                return y

        return op_mul

    if op[1] == "/":
        n = int(op[2])
        def op_div(x):
            nonlocal n
            y = div(n, x)
            if y > 9999:
                return x
            else:
                return y

        return op_div

    if op == "[oct]":
        def op_oct(x):
            y = to_oct(x)
            if y > 9999:
                return x
            else:
                return y

        return op_oct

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
curlist = [0]
nextlist = []
allfound = False
while not allfound:
    for op in oplist:
        for x in curlist:
            y = op(x)
            if not y in vals:
                vals.add(y)
                nextlist.append(y)

    if len(nextlist) > 0:
        curlist = nextlist
        nextlist = []
    else:
        allfound = True
        break


print(sum(vals))
