#!/usr/bin/env python3

"""
# Advent of Code - Day 24: It Hangs in the Balance (Part 2)

Split presents into 4 groups of equal weight, find the smallest group.
"""

from functools import reduce
from itertools import combinations
import sys
import unittest

def find_subset_with_sum(target, numbers):
    for i in range(len(numbers)):
        for c in combinations(numbers, i + 1):
            if sum(c) == target:
                return c
    return None

def main(path):
    with open(path, encoding='utf-8') as file:
        numbers = [int(line) for line in file]
    sum_of_numbers = sum(numbers)
    assert sum_of_numbers % 4 == 0
    print(reduce(lambda x, y: x * y, find_subset_with_sum(sum_of_numbers // 4, numbers), 1))

class Test(unittest.TestCase):

    def test_example(self):
        self.assertEqual((4, 11), find_subset_with_sum(15, [1, 2, 3, 4, 5, 7, 8, 9, 10, 11]))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
