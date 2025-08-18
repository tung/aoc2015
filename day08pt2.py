#!/usr/bin/env python3

"""
# Advent of Code - Day 8: Matchsticks (Part 2)

Character lengths of encoded string literals.
"""

import sys
import unittest

def encoded_length(literal):
    new_length = 2
    for c in literal:
        new_length += 2 if c in '\\"' else 1
    return new_length

def main(filename):
    total = 0
    with open(filename, encoding='utf-8') as f:
        for line in f:
            lit = line.strip()
            enc_len = encoded_length(lit)
            total += enc_len - len(lit)
    print(total)

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertEqual(6, encoded_length('""'))

    def test_example_b(self):
        self.assertEqual(9, encoded_length('"abc"'))

    def test_example_c(self):
        self.assertEqual(16, encoded_length('"aaa\\"aaa"'))

    def test_example_d(self):
        self.assertEqual(11, encoded_length('"\\x27"'))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
