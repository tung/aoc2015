#!/usr/bin/env python3

"""
# Advent of Code - Day 13: Knights of the Dinner Table (Part 2)

Seat guests and yourself at a round table, optimizing for total happiness.
"""

import itertools
import sys
import unittest

class Parser:

    def __init__(self):
        self.guests = list()
        self.happiness = dict()

    def parse_line(self, line):
        line = line.strip()
        tokens = line.split()
        assert len(tokens) == 11
        guest_a = tokens[0]
        gain_or_lose = tokens[2]
        amount = int(tokens[3])
        guest_b = tokens[10].removesuffix('.')
        if guest_a not in self.guests:
            self.guests.append(guest_a)
        if guest_b not in self.guests:
            self.guests.append(guest_b)
        if gain_or_lose == 'lose':
            amount *= -1
        self.happiness[(guest_a, guest_b)] = amount

    def include_yourself(self):
        for g in self.guests:
            self.happiness[(g, '')] = 0
            self.happiness[('', g)] = 0
        self.guests.append('')

def calc_happiness(happiness, guests):
    assert len(guests) > 1
    total = 0
    for i in range(len(guests) - 1):
        total += happiness[(guests[i], guests[i + 1])]
    total += happiness[(guests[-1], guests[0])]
    total += happiness[(guests[0], guests[-1])]
    for i in range(len(guests) - 1):
        total += happiness[(guests[i + 1], guests[i])]
    return total

def optimal_happiness(happiness, guests):
    max_happiness = -sys.maxsize
    for g in itertools.permutations(guests):
        h = calc_happiness(happiness, g)
        if h > max_happiness:
            max_happiness = h
    return max_happiness

def main(filename):
    p = Parser()
    with open(filename, encoding='utf-8') as f:
        for line in f:
            p.parse_line(line)
    p.include_yourself()
    print(optimal_happiness(p.happiness, p.guests))

class Test(unittest.TestCase):

    def setUp(self):
        self.p = Parser()
        self.p.parse_line('Alice would gain 54 happiness units by sitting next to Bob.')
        self.p.parse_line('Alice would lose 79 happiness units by sitting next to Carol.')
        self.p.parse_line('Alice would lose 2 happiness units by sitting next to David.')
        self.p.parse_line('Bob would gain 83 happiness units by sitting next to Alice.')
        self.p.parse_line('Bob would lose 7 happiness units by sitting next to Carol.')
        self.p.parse_line('Bob would lose 63 happiness units by sitting next to David.')
        self.p.parse_line('Carol would lose 62 happiness units by sitting next to Alice.')
        self.p.parse_line('Carol would gain 60 happiness units by sitting next to Bob.')
        self.p.parse_line('Carol would gain 55 happiness units by sitting next to David.')
        self.p.parse_line('David would gain 46 happiness units by sitting next to Alice.')
        self.p.parse_line('David would lose 7 happiness units by sitting next to Bob.')
        self.p.parse_line('David would gain 41 happiness units by sitting next to Carol.')

    def test_example_parse(self):
        self.assertEqual(54, self.p.happiness[('Alice', 'Bob')])
        self.assertEqual(-79, self.p.happiness[('Alice', 'Carol')])
        self.assertEqual(-2, self.p.happiness[('Alice', 'David')])
        self.assertEqual(83, self.p.happiness[('Bob', 'Alice')])
        self.assertEqual(-7, self.p.happiness[('Bob', 'Carol')])
        self.assertEqual(-63, self.p.happiness[('Bob', 'David')])
        self.assertEqual(-62, self.p.happiness[('Carol', 'Alice')])
        self.assertEqual(60, self.p.happiness[('Carol', 'Bob')])
        self.assertEqual(55, self.p.happiness[('Carol', 'David')])
        self.assertEqual(46, self.p.happiness[('David', 'Alice')])
        self.assertEqual(-7, self.p.happiness[('David', 'Bob')])
        self.assertEqual(41, self.p.happiness[('David', 'Carol')])

    def test_example_happiness_intial(self):
        self.assertEqual(330, calc_happiness(self.p.happiness, self.p.guests))

    def test_include_yourself(self):
        self.p.include_yourself()
        self.assertIn('', self.p.guests)
        for g in self.p.guests:
            if g == '':
                continue
            self.assertIn((g, ''), self.p.happiness)
            self.assertIn(('', g), self.p.happiness)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
