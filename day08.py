#!/usr/bin/env python3

"""
# Advent of Code - Day 8: Matchsticks (Part 1)

Character lengths of decoded string literals.
"""

import sys
import unittest

class Parser:

    def __init__(self, rest):
        self.rest = rest
        self.mem_chars = 0

    def parse(self):
        clone = Parser(self.rest)
        if len(clone.rest) == 0:
            return
        if clone.rest[0] != '"':
            return
        clone.rest = clone.rest[1:]
        while len(clone.rest) > 0:
            if clone.rest[0] == '"':
                clone.rest = clone.rest[1:]
                self.rest = clone.rest
                self.mem_chars = clone.mem_chars
                return
            elif clone.rest[0] == '\\' and len(clone.rest) >= 2 \
                    and clone.rest[1] in '\\"':
                clone.rest = clone.rest[2:]
                clone.mem_chars += 1
            elif clone.rest[0] == '\\' and len(clone.rest) >= 4 \
                    and clone.rest[1] == 'x' \
                    and clone.rest[2] in '0123456789abcdef' \
                    and clone.rest[3] in '0123456789abcdef':
                clone.rest = clone.rest[4:]
                clone.mem_chars += 1
            else:
                clone.rest = clone.rest[1:]
                clone.mem_chars += 1

def num_chars_in_memory(literal):
    p = Parser(literal)
    p.parse()
    return p.mem_chars

def main(filename):
    total = 0
    with open(filename, encoding='utf-8') as f:
        for line in f:
            lit = line.strip()
            mem_chars = num_chars_in_memory(lit)
            total += len(lit) - mem_chars
    print(total)

class Test(unittest.TestCase):

    def test_example_a(self):
        p = Parser('""')
        p.parse()
        self.assertEqual('', p.rest)
        self.assertEqual(0, p.mem_chars)

    def test_example_b(self):
        p = Parser('"abc"')
        p.parse()
        self.assertEqual('', p.rest)
        self.assertEqual(3, p.mem_chars)

    def test_example_c(self):
        p = Parser('"aaa\\"aaa"')
        p.parse()
        self.assertEqual('', p.rest)
        self.assertEqual(7, p.mem_chars)

    def test_example_d(self):
        p = Parser('"\\x27"')
        p.parse()
        self.assertEqual('', p.rest)
        self.assertEqual(1, p.mem_chars)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
