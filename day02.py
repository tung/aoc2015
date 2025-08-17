#!/usr/bin/env python3

"""
# Advent of Code - Day 2: I Was Told There Would Be No Math (Part 1)

Elves wrap presents; how much wrapping paper do they need?
"""

import sys
import unittest

def paper_for_one_box(l, w, h):
    dims = []
    dims.append(l * w)
    dims.append(w * h)
    dims.append(h * l)
    smallest = dims[0]
    for d in dims[1:]:
        if d < smallest:
            smallest = d
    return 2 * (dims[0] + dims[1] + dims[2]) + smallest

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertEqual(58, paper_for_one_box(2, 3, 4))

    def test_example_b(self):
        self.assertEqual(43, paper_for_one_box(1, 1, 10))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
    else:
        with open(sys.argv[1], encoding='utf-8') as f:
            total = 0
            for line in f:
                dims = line.split('x')
                l = int(dims[0])
                w = int(dims[1])
                h = int(dims[2])
                total += paper_for_one_box(l, w, h)
            print(total)
