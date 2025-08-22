#!/usr/bin/env python3

"""
# Advent of Code - Day 16: Aunt Sue (Part 2)

Figure out which of 500 Aunt Sues to reply to, given clues and partial facts.
Some clues mean more than ('cats', 'trees') or less than ('pomeranians',
'goldfish') the given number.
"""

import sys
import unittest

CLUES = {
    'children': 3,
    'cats': 7,
    'samoyeds': 2,
    'pomeranians': 3,
    'akitas': 0,
    'vizslas': 0,
    'goldfish': 5,
    'trees': 3,
    'cars': 2,
    'perfumes': 1,
}

def parse_line(line):
    result = dict()
    tokens = line.strip().split()
    assert len(tokens) >= 4
    for t in range(2, len(tokens) - 1, 2):
        key = tokens[t].removesuffix(':')
        value = tokens[t + 1].removesuffix(',')
        result[key] = int(value)
    return result

def rate_sue(sue):
    global CLUES
    score = 0
    for c in CLUES:
        if c in sue:
            if c in ['cats', 'trees']:
                if sue[c] > CLUES[c]:
                    score += 1
                else:
                    return 0
            elif c in ['pomeranians', 'goldfish']:
                if sue[c] < CLUES[c]:
                    score += 1
                else:
                    return 0
            else:
                if sue[c] == CLUES[c]:
                    score += 1
                else:
                    return 0
    return score

def best_sue(sues):
    if len(sues) < 1:
        return None
    best_rating = rate_sue(sues[0])
    best_rated = 0
    for i in range(1, len(sues)):
        rating = rate_sue(sues[i])
        if rating > best_rating:
            best_rating = rating
            best_rated = i
    return best_rated + 1

def main(path):
    with open(path, encoding='utf-8') as file:
        sues = [parse_line(line) for line in file]
    print(best_sue(sues))

class Test(unittest.TestCase):

    def setUp(self):
        lines = [
            'Sue 1: children: 3, cats: 8',
            'Sue 2: samoyeds: 2, pomeranians: 2, akitas: 0, vizslas: 0',
            'Sue 3: goldfish: 4, trees: 4, cars: 2',
            'Sue 4: children: 9, cats: 7',
            'Sue 5: samoyeds: 9, pomeranians: 9, akitas: 0, vizslas: 0',
            'Sue 6: goldfish: 9, trees: 9, cars: 9, perfumes: 1',
        ]
        self.sues = [parse_line(l) for l in lines]

    def test_parse_line(self):
        self.assertEqual(self.sues[0]['children'], 3)
        self.assertEqual(self.sues[0]['cats'], 8)
        self.assertEqual(self.sues[1]['samoyeds'], 2)
        self.assertEqual(self.sues[1]['pomeranians'], 2)
        self.assertEqual(self.sues[1]['akitas'], 0)
        self.assertEqual(self.sues[1]['vizslas'], 0)
        self.assertEqual(self.sues[2]['goldfish'], 4)
        self.assertEqual(self.sues[2]['trees'], 4)
        self.assertEqual(self.sues[2]['cars'], 2)

    def test_rate_sue(self):
        self.assertEqual(2, rate_sue(self.sues[0]))
        self.assertEqual(4, rate_sue(self.sues[1]))
        self.assertEqual(3, rate_sue(self.sues[2]))
        self.assertEqual(0, rate_sue(self.sues[3]))
        self.assertEqual(0, rate_sue(self.sues[4]))
        self.assertEqual(0, rate_sue(self.sues[5]))

    def test_best_sue(self):
        self.assertEqual(2, best_sue(self.sues))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
