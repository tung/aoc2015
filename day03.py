#!/usr/bin/env python3

"""
# Advent of Code - Day 3: Perfectly Spherical Houses In A Vacuum (Part 1)

Santa delivers to a grid of houses; how many get at least one present?
"""

from collections import namedtuple
import sys
import unittest

Position = namedtuple('Position', ['x', 'y'])

def num_houses_visited(directions):
    positions = set()
    pos = Position(0, 0)
    for d in directions:
        positions.add(pos)
        if d == '^':
            pos = Position(pos.x, pos.y - 1)
        elif d == 'v':
            pos = Position(pos.x, pos.y + 1)
        elif d == '<':
            pos = Position(pos.x - 1, pos.y)
        elif d == '>':
            pos = Position(pos.x + 1, pos.y)
    positions.add(pos)
    return len(positions)

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertEqual(2, num_houses_visited('>'))

    def test_example_b(self):
        self.assertEqual(4, num_houses_visited('^>v<'))

    def test_example_c(self):
        self.assertEqual(2, num_houses_visited('^v^v^v^v^v'))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
    else:
        with open(sys.argv[1], encoding='utf-8') as f:
            print(num_houses_visited(f.read()))
