#!/usr/bin/env python3

"""
# Advent of Code - Day 10: Elves Look, Elves Say (Part 1)

Elves play a game of replicating digits for 40 steps.

Start with a string of digits.  Transform it so that each stretch of repeated
digits is replaced by the number of repetitions, followed by the digit itself.

Repeat this process 40 times.  What is the length of the result?
"""

import sys
import unittest

def digit_count_stack(count_digit_pair, out_stack):
    out_stack.clear()
    out_stack.append((1, count_digit_pair[1]))
    count = count_digit_pair[0]
    while count > 0:
        digit = count % 10
        if digit == out_stack[-1][1]:
            out_stack[-1] = (out_stack[-1][0] + 1, digit)
        else:
            out_stack.append((1, digit))
        count //= 10

def transform(digits):
    new_digits = []
    stack = []
    for d in digits:
        digit_count_stack(d, stack)
        while len(stack) > 0:
            s = stack.pop()
            if len(new_digits) > 0 and s[1] == new_digits[-1][1]:
                new_digits[-1] = (s[0] + new_digits[-1][0], s[1])
            else:
                new_digits.append(s)
    return new_digits

def parse(text):
    digits = []
    for c in text.strip():
        c = int(c)
        if len(digits) > 0 and digits[-1][1] == c:
            digits[-1] = (digits[-1][0] + 1, c)
        else:
            digits.append((1, c))
    return digits

def count_digits(digits):
    total = 0
    for d in digits:
        total += d[0]
    return total

def main(filename):
    with open(filename, encoding='utf-8') as f:
        text = f.read()
    digits = parse(text)
    for _ in range(40):
        digits = transform(digits)
    print(count_digits(digits))

class Test(unittest.TestCase):

    def test_digit_count_stack(self):
        s = []
        digit_count_stack((1, 1), s)
        self.assertEqual([(2, 1)], s)
        digit_count_stack((9, 1), s)
        self.assertEqual([(1, 1), (1, 9)], s)
        digit_count_stack((123, 4), s)
        self.assertEqual([(1, 4), (1, 3), (1, 2), (1, 1)], s)

    def test_transform(self):
        d = [(1, 1)]
        d = transform(d)
        self.assertEqual([(2, 1)], d)
        d = transform(d)
        self.assertEqual([(1, 2), (1, 1)], d)
        d = transform(d)
        self.assertEqual([(1, 1), (1, 2), (2, 1)], d)
        d = transform(d)
        self.assertEqual([(3, 1), (2, 2), (1, 1)], d)

    def test_parse(self):
        self.assertEqual([(1, 1)], parse('1'))
        self.assertEqual([(5, 2)], parse('22222'))
        self.assertEqual([(16, 3)], parse('3333333333333333'))
        self.assertEqual([(1, 9), (2, 8), (3, 7), (5, 6)], parse('98877766666'))

    def test_example(self):
        self.assertEqual([(2, 1)], transform(parse('1')))
        self.assertEqual([(1, 2), (1, 1)], transform(parse('11')))
        self.assertEqual([(1, 1), (1, 2), (2, 1)], transform(parse('21')))
        self.assertEqual([(3, 1), (2, 2), (1, 1)], transform(parse('1211')))
        self.assertEqual([(1, 3), (1, 1), (2, 2), (2, 1)], transform(parse('111221')))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
