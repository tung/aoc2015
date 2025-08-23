#!/usr/bin/env python3

"""
# Advent of Code - Day 19: Medicine for Rudolph (Part 2)

Count the least number of rule applications needed to get from the base string
`e` to the long medicine molecule string in the input.
"""

import sys
import unittest

class Parser:

    def __init__(self):
        self.rules = dict()
        self.molecule = None

    def parse_line(self, line):
        line = line.strip()
        if line == '':
            return
        elif '=>' in line:
            tokens = line.split()
            assert len(tokens) == 3
            key = tokens[2]
            value = tokens[0]
            self.rules[key] = value
        else:
            self.molecule = line

def min_steps_to_e(rules, string):
    steps = 0
    best_rules = list()
    while string != 'e':
        farthest_pos = -1
        for key in rules:
            r_idx = string.rfind(key)
            if r_idx < farthest_pos:
                continue
            elif r_idx > farthest_pos:
                farthest_pos = r_idx
                best_rules.clear()
            best_rules.append(key)
        if farthest_pos == -1:
            raise RuntimeError(f'{steps=} {string=}')
        if len(best_rules) > 1:
            raise RuntimeError(f'{best_rules=}')
        splits = string.rsplit(best_rules[0], maxsplit=1)
        string = splits[0] + rules[best_rules[0]] + splits[1]
        steps += 1
        best_rules.clear()
    return steps

def main(path):
    p = Parser()
    with open(path, encoding='utf-8') as file:
        for line in file:
            p.parse_line(line)
    print(min_steps_to_e(p.rules, p.molecule))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
