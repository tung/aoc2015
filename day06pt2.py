#!/usr/bin/env python3

"""
# Advent of Code - Day 6: Probably a Fire Hazard (Part 2)

Brightening/darkening lights in a grid.
"""

import collections
import sys
import unittest

Instruction = collections.namedtuple('Instruction', ['action', 'x1', 'y1', 'x2', 'y2'])

def parse_coords(line):
    coord_split = line.split(' through ')
    coord_a = coord_split[0].split(',')
    coord_b = coord_split[1].split(',')
    return [int(coord_a[0]), int(coord_a[1]), int(coord_b[0]), int(coord_b[1])]

def parse_instruction(line):
    action = None
    if line.startswith('turn on '):
        line = line.removeprefix('turn on ')
        action = 'turn on'
    elif line.startswith('toggle '):
        line = line.removeprefix('toggle ')
        action = 'toggle'
    elif line.startswith('turn off '):
        line = line.removeprefix('turn off ')
        action = 'turn off'
    else:
        return None
    coords = parse_coords(line)
    return Instruction(action, coords[0], coords[1], coords[2], coords[3])

def follow_instruction(grid, width, line):
    inst = parse_instruction(line)
    if inst.action == 'turn on':
        for y in range(inst.y1, inst.y2 + 1):
            for x in range(inst.x1, inst.x2 + 1):
                grid[y * width + x] += 1
    elif inst.action == 'toggle':
        for y in range(inst.y1, inst.y2 + 1):
            for x in range(inst.x1, inst.x2 + 1):
                grid[y * width + x] += 2
    elif inst.action == 'turn off':
        for y in range(inst.y1, inst.y2 + 1):
            for x in range(inst.x1, inst.x2 + 1):
                if grid[y * width + x] > 0:
                    grid[y * width + x] -= 1

def count_lit(grid):
    total = 0
    for c in grid:
        total += c
    return total

class Test(unittest.TestCase):

    def test_turn_on(self):
        parsed = parse_instruction('turn on 0,1 through 888,999')
        self.assertEqual('turn on', parsed.action)
        self.assertEqual(0, parsed.x1)
        self.assertEqual(1, parsed.y1)
        self.assertEqual(888, parsed.x2)
        self.assertEqual(999, parsed.y2)

    def test_toggle(self):
        parsed = parse_instruction('toggle 0,1 through 888,999')
        self.assertEqual('toggle', parsed.action)
        self.assertEqual(0, parsed.x1)
        self.assertEqual(1, parsed.y1)
        self.assertEqual(888, parsed.x2)
        self.assertEqual(999, parsed.y2)

    def test_turn_off(self):
        parsed = parse_instruction('turn off 0,1 through 888,999')
        self.assertEqual('turn off', parsed.action)
        self.assertEqual(0, parsed.x1)
        self.assertEqual(1, parsed.y1)
        self.assertEqual(888, parsed.x2)
        self.assertEqual(999, parsed.y2)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
    else:
        width = 1000
        height = 1000
        grid = [0 for _ in range(width * height)]
        with open(sys.argv[1], encoding='utf-8') as f:
            for line in f:
                follow_instruction(grid, width, line)
        print(count_lit(grid))
