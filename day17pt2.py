#!/usr/bin/env python3

"""
# Advent of Code - Day 17: No Such Thing as Too Much (Part 2)

Elves store eggnog in containers; how many ways can they do it with the minimum
number of containers?
"""

import sys
import unittest

def sum_containers(containers, combo):
    result = 0
    for i in range(len(containers)):
        if combo & (1 << i) != 0:
            result += containers[i]
    return result

def count_min_combos(containers, amount):
    combos = [set() for _ in range(amount + 1)]
    combos[0].add(0)
    for a in range(0, amount):
        for prev_combo in combos[a]:
            for i in range(len(containers)):
                bit = 1 << i
                if prev_combo & bit == 0:
                    new_combo = prev_combo | bit
                    new_combo_amount = sum_containers(containers, new_combo)
                    if new_combo_amount < len(combos):
                        combos[new_combo_amount].add(new_combo)
    min_containers = min(c.bit_count() for c in combos[amount])
    ways = 0
    for combo in combos[amount]:
        if combo.bit_count() == min_containers:
            ways += 1
    return ways

def main(path):
    with open(path, encoding='utf-8') as file:
        containers = [int(line.strip()) for line in file]
    print(count_min_combos(containers, 150))

class Test(unittest.TestCase):

    def setUp(self):
        self.containers = [20, 15, 10, 5, 5]

    def test_example(self):
        self.assertEqual(3, count_min_combos(self.containers, 25))

    def test_sum_containers(self):
        self.assertEqual(20 + 15, sum_containers(self.containers, (1 << 0) | (1 << 1)))
        self.assertEqual(15 + 10, sum_containers(self.containers, (1 << 1) | (1 << 2)))
        self.assertEqual(10 + 5, sum_containers(self.containers, (1 << 2) | (1 << 3)))
        self.assertEqual(5 + 5, sum_containers(self.containers, (1 << 3) | (1 << 4)))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
