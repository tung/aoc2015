#!/usr/bin/env python3

"""
# Advent of Code - Day 2: I Was Told There Would Be No Math (Part 2)

Elves wrap presents; how much ribbon do they need?
"""

import sys
import unittest

def smallest_perimeter(l, w, h):
    dims = [l, w, h]
    dims.sort()
    return 2 * (dims[0] + dims[1])

def ribbon_for_one_box(l, w, h):
    return smallest_perimeter(l, w, h) + l * w * h

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertEqual(34, ribbon_for_one_box(2, 3, 4))

    def test_example_b(self):
        self.assertEqual(14, ribbon_for_one_box(1, 1, 10))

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
                total += ribbon_for_one_box(l, w, h)
            print(total)
