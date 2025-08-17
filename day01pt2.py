#!/usr/bin/env python3

"""
# Advent of Code - Day 1: Not Quite Lisp (Part 2)

Santa goes up and down an elevator; when does he first get to the basement?
"""

import sys
import unittest

def process(data):
    pos = 0
    floor = 0
    for c in data:
        pos += 1
        if c == '(':
            floor += 1
        elif c == ')':
            floor -= 1
        if floor < 0:
            return pos
    return None

class Test(unittest.TestCase):

    def test_examples(self):
        cases = [
            (3, '())'),
            (1, '))('),
            (1, ')))'),
            (1, ')())())'),
        ]
        for case in cases:
            with self.subTest(result=case[0], data=case[1]):
                self.assertEqual(case[0], process(case[1]))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        with open(sys.argv[1], encoding='utf-8') as f:
            f_data = f.read()
            print(process(f_data))
