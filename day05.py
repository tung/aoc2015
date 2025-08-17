#!/usr/bin/env python3

"""
# Advent of Code - Day 5: Doesn't He Have Intern Elves For This? (Part 1)

Santa judges strings as naughty/nice depending on rules.
"""

import sys
import unittest

def count_vowels(text):
    num_vowels = 0
    for c in text:
        if c in 'aeiou':
            num_vowels += 1
    return num_vowels

def has_double_letter(text):
    for i in range(len(text) - 1):
        if text[i] == text[i + 1]:
            return True
    return False

def has_bad_pair(text):
    if 'ab' in text: return True
    if 'cd' in text: return True
    if 'pq' in text: return True
    if 'xy' in text: return True
    return False

def nice(text):
    return count_vowels(text) >= 3 and has_double_letter(text) and not has_bad_pair(text)

class Test(unittest.TestCase):

    def test_example_a(self):
        self.assertTrue(nice('ugknbfddgicrmopn'))

    def test_example_b(self):
        self.assertTrue(nice('aaa'))

    def test_example_c(self):
        # False because it lacks a double letter.
        self.assertFalse(nice('jchzalrnumimnmhp'))

    def test_example_d(self):
        # False because it contains the string 'xy'.
        self.assertFalse(nice('haegwjzuvuyypxyu'))

    def test_example_e(self):
        # False because it contains only one vowel.
        self.assertFalse(nice('dvszwmarrgswjxmb'))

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
