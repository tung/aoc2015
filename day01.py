#!/usr/bin/env python3

"""
# Advent of Code - Day 1: Not Quite Lisp (Part 1)

Santa goes up and down an elevator; where does he end up?
"""

import sys
import unittest

def process(data):
    floor = 0
    for c in data:
        if c == '(':
            floor += 1
        elif c == ')':
            floor -= 1
    return floor

class Test(unittest.TestCase):

    def test_examples(self):
        cases = [
            (0, '(())'),
            (0, '()()'),
            (3, '((('),
            (3, '(()(()('),
            (3, '))((((('),
            (-1, '())'),
            (-1, '))('),
            (-3, ')))'),
            (-3, ')())())'),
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
