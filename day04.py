#!/usr/bin/env python3

"""
# Advent of Code - Day 4: The Ideal Stocking Stuffer (Part 1)

Mining AdventCoins with MD5; find an input that gets five leading zeros.
"""

import hashlib
import sys
import unittest

def mine(key, zeroes):
    h_key = hashlib.md5(key.encode('utf-8'), usedforsecurity=False)
    zeroes_str = '0' * zeroes
    for i in range(sys.maxsize):
        h = h_key.copy()
        h.update(str(i).encode('utf-8'))
        if h.hexdigest().startswith(zeroes_str):
            return i
    return None

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertEqual(609043, mine('abcdef', 5))

    def test_example_b(self):
        self.assertEqual(1048970, mine('pqrstuv', 5))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
    else:
        with open(sys.argv[1], encoding='utf-8') as f:
            key = f.read().strip()
        print(mine(key, 5))
