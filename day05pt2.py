#!/usr/bin/env python3

"""
# Advent of Code - Day 5: Doesn't He Have Intern Elves For This? (Part 2)

Santa judges strings as naughty/nice depending on different rules.
"""

import sys
import unittest

def has_repeat_pair(text):
    if len(text) < 4:
        return False
    for i in range(len(text) - 3):
        pair = text[i] + text[i + 1]
        if pair in text[i + 2:]:
            return True
    return False

def has_letter_sandwich(text):
    if len(text) < 3:
        return False
    for i in range(len(text) - 2):
        if text[i] == text[i + 2]:
            return True
    return False

def nice(text):
    return has_repeat_pair(text) and has_letter_sandwich(text)

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertTrue(nice('qjhvhtzxzqqjkmpb'))

    def test_example_b(self):
        self.assertTrue(nice('xxyxx'))

    def test_example_c(self):
        # False because it lacks a letter that repeats with a one letter in between.
        self.assertFalse(nice('uurcxstgmygtbstg'))

    def test_example_d(self):
        # False because no pair of letters is repeated.
        self.assertFalse(nice('ieodomkazucvgmuy'))

    def test_double_at_end(self):
        self.assertTrue(has_repeat_pair('xyxy'))
        self.assertTrue(nice('abcdxyxy'))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
    else:
        total = 0
        with open(sys.argv[1], encoding='utf-8') as f:
            for line in f:
                if nice(line.strip()):
                    total += 1
        print(total)
