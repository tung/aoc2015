#!/usr/bin/env python3

"""
# Advent of Code - Day 3: Perfectly Spherical Houses In A Vacuum (Part 2)

Santa and Robo-Santa deliver to a grid of houses; how many get a present?
"""

from collections import namedtuple
import sys
import unittest

Position = namedtuple('Position', ['x', 'y'])

def move(pos, d):
    if d == '^':
        return Position(pos.x, pos.y - 1)
    elif d == 'v':
        return Position(pos.x, pos.y + 1)
    elif d == '<':
        return Position(pos.x - 1, pos.y)
    elif d == '>':
        return Position(pos.x + 1, pos.y)
    return pos

def num_houses_visited(directions):
    positions = set()
    pos1 = Position(0, 0)
    pos2 = Position(0, 0)
    robo = False
    for d in directions:
        positions.add(pos1)
        positions.add(pos2)
        if robo:
            pos2 = move(pos2, d)
        else:
            pos1 = move(pos1, d)
        robo = not robo
    positions.add(pos1)
    positions.add(pos2)
    return len(positions)

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertEqual(3, num_houses_visited('^v'))

    def test_example_b(self):
        self.assertEqual(3, num_houses_visited('^>v<'))

    def test_example_c(self):
        self.assertEqual(11, num_houses_visited('^v^v^v^v^v'))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
    else:
        with open(sys.argv[1], encoding='utf-8') as f:
            print(num_houses_visited(f.read()))
