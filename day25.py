#!/usr/bin/env python3

"""
# Advent of Code - Day 25: Let It Snow

Find the code of a specific grid cell, filled in by a formula.
"""

import sys
import unittest

def generate():
    row = 1
    col = 1
    code = 20151125
    while True:
        yield (row, col, code)
        code = code * 252533 % 33554393
        if row == 1:
            row = col + 1
            col = 1
        else:
            row -= 1
            col += 1

def parse_input(text):
    nums = list()
    for token in text.split():
        if len(token) > 0 and '0' <= token[0] <= '9':
            nums.append(int(token.rstrip(',.')))
    return nums

def main(path):
    with open(path, encoding='utf-8') as file:
        nums = parse_input(file.read())
    assert len(nums) == 2
    for (row, col, code) in generate():
        if row == nums[0] and col == nums[1]:
            print(code)
            break

class Test(unittest.TestCase):

    def test_example(self):
        g = generate()
        self.assertEqual((1, 1, 20151125), g.send(None))
        self.assertEqual((2, 1, 31916031), g.send(None))
        self.assertEqual((1, 2, 18749137), g.send(None))
        self.assertEqual((3, 1, 16080970), g.send(None))
        self.assertEqual((2, 2, 21629792), g.send(None))
        self.assertEqual((1, 3, 17289845), g.send(None))

    def test_parse_input(self):
        t = 'To continue, please consult the code grid in the manual.  ' + \
            'Enter the code at row 2, column 3.\n'
        self.assertEqual([2, 3], parse_input(t))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
