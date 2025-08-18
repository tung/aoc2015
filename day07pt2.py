#!/usr/bin/env python3

"""
# Advent of Code - Day 7: Some Assembly Required (Part 2)

Logic gate network, but run twice.
"""

from collections import namedtuple
import sys
import unittest

Const = namedtuple('Const', ['dest', 'num1'])
Thru = namedtuple('Thru', ['dest', 'in1'])
And = namedtuple('And', ['dest', 'in1', 'in2'])
ConstAnd = namedtuple('ConstAnd', ['dest', 'num1', 'in2'])
Or = namedtuple('Or', ['dest', 'in1', 'in2'])
Not = namedtuple('Not', ['dest', 'in1'])
LeftShift = namedtuple('LeftShift', ['dest', 'in1', 'num2'])
RightShift = namedtuple('RightShift', ['dest', 'in1', 'num2'])

def parse_const(tokens):
    return Const(tokens[2], int(tokens[0]))

def parse_thru(tokens):
    return Thru(tokens[2], tokens[0])

def parse_and(tokens):
    return And(tokens[4], tokens[0], tokens[2])

def parse_const_and(tokens):
    return ConstAnd(tokens[4], int(tokens[0]), tokens[2])

def parse_or(tokens):
    return Or(tokens[4], tokens[0], tokens[2])

def parse_not(tokens):
    return Not(tokens[3], tokens[1])

def parse_left_shift(tokens):
    return LeftShift(tokens[4], tokens[0], int(tokens[2]))

def parse_right_shift(tokens):
    return RightShift(tokens[4], tokens[0], int(tokens[2]))

def parse(line):
    tokens = line.split()
    if len(tokens) == 3 and tokens[1] == '->':
        if '0' <= tokens[0][0] <= '9':
            return parse_const(tokens)
        else:
            return parse_thru(tokens)
    elif len(tokens) == 5 and tokens[1] == 'AND':
        if '0' <= tokens[0][0] <= '9':
            return parse_const_and(tokens)
        else:
            return parse_and(tokens)
    elif len(tokens) == 5 and tokens[1] == 'OR':
        return parse_or(tokens)
    elif len(tokens) == 4 and tokens[0] == 'NOT':
        return parse_not(tokens)
    elif len(tokens) == 5 and tokens[1] == 'LSHIFT':
        return parse_left_shift(tokens)
    elif len(tokens) == 5 and tokens[1] == 'RSHIFT':
        return parse_right_shift(tokens)
    raise RuntimeError("unknown line format")

def sort_network(unsorted_network):
    seen_outputs = set()
    sorted_network = []
    while len(unsorted_network) > 0:
        one = unsorted_network.pop()
        if type(one) == Const \
                or (type(one) in { Thru, Not } and one.in1 in seen_outputs) \
                or (type(one) in { And, Or } \
                    and one.in1 in seen_outputs and one.in2 in seen_outputs) \
                or (type(one) == ConstAnd and one.in2 in seen_outputs) \
                or (type(one) in { LeftShift, RightShift } and one.in1 in seen_outputs):
            seen_outputs.add(one.dest)
            sorted_network.append(one)
        else:
            unsorted_network.add(one)
    return sorted_network

def run_network(sorted_network):
    wires = {}
    for one in sorted_network:
        if type(one) == Const:
            wires[one.dest] = one.num1
        elif type(one) == Thru:
            wires[one.dest] = wires[one.in1]
        elif type(one) == And:
            wires[one.dest] = wires[one.in1] & wires[one.in2]
        elif type(one) == ConstAnd:
            wires[one.dest] = one.num1 & wires[one.in2]
        elif type(one) == Or:
            wires[one.dest] = wires[one.in1] | wires[one.in2]
        elif type(one) == Not:
            wires[one.dest] = wires[one.in1] ^ 65535
        elif type(one) == LeftShift:
            wires[one.dest] = (wires[one.in1] << one.num2) & 65535
        elif type(one) == RightShift:
            wires[one.dest] = wires[one.in1] >> one.num2
    return wires

def main(filename):
    unsorted_network = set()
    with open(filename, encoding='utf-8') as f:
        for line in f:
            unsorted_network.add(parse(line))
    sorted_network = sort_network(unsorted_network)
    wires = run_network(sorted_network)
    sorted_network_2 = []
    for one in sorted_network:
        if type(one) == Const and one.dest == 'b':
            sorted_network_2.append(Const('b', wires['a']))
        else:
            sorted_network_2.append(one)
    wires = run_network(sorted_network_2)
    print(wires['a'])

class Test(unittest.TestCase):

    def test_const(self):
        res = parse('123 -> abc')
        self.assertIs(Const, type(res))
        self.assertEqual('abc', res.dest)
        self.assertEqual(123, res.num1)

    def test_thru(self):
        res = parse('abc -> def')
        self.assertIs(Thru, type(res))
        self.assertEqual('def', res.dest)
        self.assertEqual('abc', res.in1)

    def test_and(self):
        res = parse('abc AND def -> ghi')
        self.assertIs(And, type(res))
        self.assertEqual('ghi', res.dest)
        self.assertEqual('abc', res.in1)
        self.assertEqual('def', res.in2)

    def test_const_and(self):
        res = parse('123 AND def -> ghi')
        self.assertIs(ConstAnd, type(res))
        self.assertEqual('ghi', res.dest)
        self.assertEqual(123, res.num1)
        self.assertEqual('def', res.in2)

    def test_or(self):
        res = parse('abc OR def -> ghi')
        self.assertIs(Or, type(res))
        self.assertEqual('ghi', res.dest)
        self.assertEqual('abc', res.in1)
        self.assertEqual('def', res.in2)

    def test_not(self):
        res = parse('NOT abc -> def')
        self.assertIs(Not, type(res))
        self.assertEqual('def', res.dest)
        self.assertEqual('abc', res.in1)

    def test_left_shift(self):
        res = parse('abc LSHIFT 2 -> def')
        self.assertIs(LeftShift, type(res))
        self.assertEqual('def', res.dest)
        self.assertEqual('abc', res.in1)
        self.assertEqual(2, res.num2)

    def test_right_shift(self):
        res = parse('abc RSHIFT 2 -> def')
        self.assertIs(RightShift, type(res))
        self.assertEqual('def', res.dest)
        self.assertEqual('abc', res.in1)
        self.assertEqual(2, res.num2)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
    else:
        main(sys.argv[1])
