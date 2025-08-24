#!/usr/bin/env python3

"""
# Advent of Code - Day 20: Infinite Elves and Infinite Houses (Part 2)

Elves deliver presents to houses; find the house that gets at least a certain
number of presents.  The amount of houses delivered to and presents delivered
are tweaked.
"""

import math
import itertools
import sys
import unittest

def presents(house_num):
    count = 0
    for i in range(1, house_num + 1):
        if house_num % i == 0:
            count += i
    return count * 10

def find_house(min_presents):
    houses = [11 for x in range(min_presents)]
    for i in range(2, min_presents // 10):
        for j in range(i, min(min_presents - 1, i * 50 + 1), i):
            houses[j] += i * 11
    for j in range(len(houses)):
        if houses[j] >= min_presents:
            print(houses[j])
            return j
    return None

def main(path):
    with open(path, encoding='utf-8') as file:
        min_presents = int(file.read().strip())
    print(find_house(min_presents))

class Test(unittest.TestCase):

    def test_example(self):
        self.assertEqual(10, presents(1))
        self.assertEqual(30, presents(2))
        self.assertEqual(40, presents(3))
        self.assertEqual(70, presents(4))
        self.assertEqual(60, presents(5))
        self.assertEqual(120, presents(6))
        self.assertEqual(80, presents(7))
        self.assertEqual(150, presents(8))
        self.assertEqual(130, presents(9))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
