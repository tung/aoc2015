#!/usr/bin/env python3

"""
# Advent of Code - Day 19: Medicine for Rudolph (Part 1)

Count distinct medicine molecules that can be made by applying rules once.
"""

import sys
import unittest

class Parser:

    def __init__(self):
        self.rules = dict()
        self.start = None

    def parse_line(self, line):
        line = line.strip()
        if line == '':
            return
        elif '=>' in line:
            tokens = line.split()
            assert len(tokens) == 3
            key = tokens[0]
            value = tokens[2]
            if key not in self.rules:
                self.rules[key] = list()
            self.rules[key].append(value)
        else:
            self.start = line

def apply_rules_once(rules, base, outputs):
    for rule_key in rules:
        splits = base.split(rule_key)
        for s in range(1, len(splits)):
            for subst in rules[rule_key]:
                applied = rule_key.join(splits[0:s]) + subst + rule_key.join(splits[s:])
                outputs.add(applied)

def main(path):
    p = Parser()
    with open(path, encoding='utf-8') as file:
        for line in file:
            p.parse_line(line)
    outputs = set()
    apply_rules_once(p.rules, p.start, outputs)
    print(len(outputs))

class Test(unittest.TestCase):

    def setUp(self):
        lines = [
            'H => HO\n',
            'H => OH\n',
            'O => HH\n',
            '\n',
            'HOH\n',
        ]
        p = Parser()
        for line in lines:
            p.parse_line(line)
        self.p = p

    def test_parser(self):
        self.assertEqual(['HO', 'OH'], self.p.rules['H'])
        self.assertEqual(['HH'], self.p.rules['O'])
        self.assertEqual(self.p.start, 'HOH')

    def test_example(self):
        o = set()
        apply_rules_once(self.p.rules, self.p.start, o)
        self.assertIn('HOOH', o)
        self.assertIn('HOHO', o)
        self.assertIn('OHOH', o)
        self.assertIn('HHHH', o)
        self.assertEqual(4, len(o))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
