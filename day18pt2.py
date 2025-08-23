#!/usr/bin/env python3

"""
# Advent of Code - Day 18: Like a GIF For Your Yard (Part 1)

100x100 grid of lights that update like Game of Life; neighbors don't wrap.
Now the four corner lights are stuck on and can't be turned off.
"""

import sys
import unittest

class Grid:

    def __init__(self):
        self.cells = list()
        self.width = 0
        self.height = 0

    def read_line(self, line):
        num = 0
        for c in line.strip():
            self.cells.append(1 if c == '#' else 0)
            num += 1
        if self.width == 0:
            self.width = num
        elif num != self.width:
            raise RuntimeError(f'line width != self.width ({num} != {self.width})')
        self.height += 1

    def cell(self, pos):
        if pos[0] < 0 or pos[0] >= self.width or pos[1] < 0 or pos[1] >= self.height:
            return 0
        return self.cells[pos[1] * self.width + pos[0]]

    def force_corners_on(self):
        self.cells[00] = 1
        self.cells[self.width - 1] = 1
        self.cells[(self.height - 1) * self.width] = 1
        self.cells[(self.height - 1) * self.width + (self.width - 1)] = 1

    def neighbors(self, pos):
        offsets = [
            (-1, -1),
            (0, -1),
            (1, -1),
            (-1, 0),
            (1, 0),
            (-1, 1),
            (0, 1),
            (1, 1),
        ]
        result = 0
        for offset in offsets:
            result += self.cell(tuple(sum(z) for z in zip(pos, offset)))
        return result

    def update(self):
        new_cells = list()
        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.neighbors((x, y))
                if self.cell((x, y)) == 1:
                    new_cells.append(1 if neighbors == 2 or neighbors == 3 else 0)
                else:
                    new_cells.append(1 if neighbors == 3 else 0)
        self.cells = new_cells
        self.force_corners_on()

def main(path):
    grid = Grid()
    with open(path, encoding='utf-8') as file:
        for line in file:
            grid.read_line(line)
    grid.force_corners_on()
    for _ in range(100):
        grid.update()
    print(sum(grid.cells))

class Test(unittest.TestCase):

    def setUp(self):
        lines = [
            '.#.#.#\n',
            '...##.\n',
            '#....#\n',
            '..#...\n',
            '#.#..#\n',
            '####..\n',
        ]
        self.grid = Grid()
        for line in lines:
            self.grid.read_line(line)
        self.grid.force_corners_on()

    def test_read_line(self):
        expected_cells = [
            1, 1, 0, 1, 0, 1,
            0, 0, 0, 1, 1, 0,
            1, 0, 0, 0, 0, 1,
            0, 0, 1, 0, 0, 0,
            1, 0, 1, 0, 0, 1,
            1, 1, 1, 1, 0, 1,
        ]
        self.assertEqual(6, self.grid.width)
        self.assertEqual(6, self.grid.height)
        self.assertEqual(expected_cells, self.grid.cells)

    def test_cell(self):
        self.assertEqual(1, self.grid.cell((0, 0)))
        self.assertEqual(1, self.grid.cell((self.grid.width - 1, 0)))
        self.assertEqual(1, self.grid.cell((0, self.grid.height - 1)))
        self.assertEqual(1, self.grid.cell((self.grid.width - 1, self.grid.height - 1)))

    def test_neighbors(self):
        self.assertEqual(1, self.grid.neighbors((0, 0)))
        self.assertEqual(1, self.grid.neighbors((self.grid.width - 1, 0)))
        self.assertEqual(2, self.grid.neighbors((0, self.grid.height - 1)))
        self.assertEqual(1, self.grid.neighbors((self.grid.width - 1, self.grid.height - 1)))
        self.assertEqual(4, self.grid.neighbors((3, 4)))

    def test_update(self):
        expected_cells = [
            1, 0, 1, 1, 0, 1,
            1, 1, 1, 1, 0, 1,
            0, 0, 0, 1, 1, 0,
            0, 0, 0, 0, 0, 0,
            1, 0, 0, 0, 1, 0,
            1, 0, 1, 1, 1, 1,
        ]
        g = Grid()
        g.width = self.grid.width
        g.height = self.grid.height
        g.cells = self.grid.cells.copy()
        g.update()
        self.assertEqual(expected_cells, g.cells)

    def test_example(self):
        g = Grid()
        g.width = self.grid.width
        g.height = self.grid.height
        g.cells = self.grid.cells.copy()
        for _ in range(5):
            g.update()
        self.assertEqual(17, sum(g.cells))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
