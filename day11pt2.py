#!/usr/bin/env python3

"""
# Advent of Code - Day 11: Corporate Policy (Part 2)

Santa rotates his password again according to some rules.
"""

import sys
import unittest

def increment(pwd_lst):
    pwd_lst[-1] += 1
    for i in range(len(pwd_lst) - 1, 0, -1):
        if pwd_lst[i] >= 26:
            pwd_lst[i] = 0
            pwd_lst[i - 1] += 1
        else:
            break

def has_banned(lst):
    for i in lst:
        i += ord('a')
        if i == ord('i') or i == ord('l') or i == ord('o'):
            return True
    return False

def has_rising_triple(lst):
    for i in range(len(lst) - 2):
        if lst[i + 1] == lst[i] + 1 and lst[i + 2] == lst[i] + 2:
            return True
    return False

def has_two_pairs(lst):
    for i in range(len(lst) - 1):
        if lst[i + 1] == lst[i]:
            first = lst[i]
            first_pos = i
            break
    else:
        return False
    for i  in range(first_pos, len(lst) - 1):
        if lst[i] != first and lst[i + 1] == lst[i]:
            return True
    return False

def next_password(pwd):
    pwd_lst = [ord(c) - ord('a') for c in pwd]
    while True:
        increment(pwd_lst)
        if not has_banned(pwd_lst) and has_rising_triple(pwd_lst) and has_two_pairs(pwd_lst):
            return ''.join([chr(c + ord('a')) for c in pwd_lst])

def main(filename):
    with open(filename, encoding='utf-8') as f:
        pwd = f.read().strip()
    print(next_password(next_password(pwd)))

class Test(unittest.TestCase):

    def test_increment(self):
        l = [0]
        increment(l)
        self.assertEqual([1], l)
        l = [0, 1]
        increment(l)
        self.assertEqual([0, 2], l)
        l = [0, 25]
        increment(l)
        self.assertEqual([1, 0], l)
        l = [0, 25, 25]
        increment(l)
        self.assertEqual([1, 0, 0], l)

    def test_has_rising_triple(self):
        self.assertTrue(has_rising_triple([1, 2, 3]))
        self.assertTrue(has_rising_triple([9, 1, 2, 3]))
        self.assertTrue(has_rising_triple([1, 2, 3, 9]))
        self.assertFalse(has_rising_triple([1, 1, 2]))
        self.assertFalse(has_rising_triple([1, 2, 2]))
        self.assertFalse(has_rising_triple([1, 1, 2, 2, 3, 3]))

    def test_has_two_pairs(self):
        self.assertTrue(has_two_pairs([1, 1, 2, 2]))
        self.assertTrue(has_two_pairs([1, 1, 9, 2, 2]))
        self.assertFalse(has_two_pairs([1, 1, 1, 1]))
        self.assertFalse(has_two_pairs([1, 1, 9, 1, 1]))

    def test_example_a(self):
        self.assertEqual('abcdffaa', next_password('abcdefgh'))

    def test_example_b(self):
        self.assertEqual('ghjaabcc', next_password('ghijklmn'))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
