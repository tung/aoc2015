#!/usr/bin/env python3

"""
# Advent of Code - Day 23: Opening the Turing Lock (Part 2)

Write an interpreter for a little virtual machine; different initial state.
"""

import sys
import unittest

def parse_rel(token):
    rel = int(token[1:])
    if token[0] == '-':
        rel *= -1
    return rel

def parse_line(line):
    tokens = line.strip().split()
    if len(tokens) == 2:
        if tokens[0] in ['hlf', 'tpl', 'inc']:
            return (tokens[0], tokens[1])
        elif tokens[0] == 'jmp':
            return ('jmp', parse_rel(tokens[1]))
    elif len(tokens) == 3:
        if tokens[0] in ['jie', 'jio']:
            return (tokens[0], tokens[1].removesuffix(','), parse_rel(tokens[2]))
    raise RuntimeError(f'{line=}')

def run_vm(state, program):
    ip = 0
    while ip < len(program):
        next_ip = ip + 1
        p = program[ip]
        if p[0] == 'hlf':
            state[p[1]] //= 2
        elif p[0] == 'tpl':
            state[p[1]] *= 3
        elif p[0] == 'inc':
            state[p[1]] += 1
        elif p[0] == 'jmp':
            next_ip = ip + p[1]
        elif p[0] == 'jie':
            if state[p[1]] & 1 == 0:
                next_ip = ip + p[2]
        elif p[0] == 'jio':
            if state[p[1]] == 1:
                next_ip = ip + p[2]
        else:
            raise RuntimeError(f'{p=}')
        ip = next_ip

def main(path):
    with open(path, encoding='utf-8') as file:
        program = [parse_line(line) for line in file]
    state = { 'a': 1, 'b': 0 }
    run_vm(state, program)
    print(state['b'])

class Test(unittest.TestCase):

    def test_parse_hlf(self):
        self.assertEqual(('hlf', 'a'), parse_line('hlf a\n'))

    def test_parse_tpl(self):
        self.assertEqual(('tpl', 'a'), parse_line('tpl a\n'))

    def test_parse_inc(self):
        self.assertEqual(('inc', 'a'), parse_line('inc a\n'))

    def test_parse_jmp(self):
        self.assertEqual(('jmp', 2), parse_line('jmp +2\n'))
        self.assertEqual(('jmp', -3), parse_line('jmp -3\n'))

    def test_parse_jie(self):
        self.assertEqual(('jie', 'a', 2), parse_line('jie a, +2\n'))
        self.assertEqual(('jie', 'b', -3), parse_line('jie b, -3\n'))

    def test_parse_jio(self):
        self.assertEqual(('jio', 'a', 2), parse_line('jio a, +2\n'))
        self.assertEqual(('jio', 'b', -3), parse_line('jio b, -3\n'))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
