#!/usr/bin/env python3

"""
# Advent of Code - Day 12: JSAbacusFramework.io (Part 2)

Add numbers found in a JSON document, but exclude objects with "red".
"""

import json
import sys
import unittest

def visit(doc):
    if type(doc) == int:
        return doc
    elif type(doc) == dict:
        num = 0
        for v in doc.values():
            if type(v) == str and v == 'red':
                return 0
            num += visit(v)
        return num
    elif type(doc) == list:
        num = 0
        for v in doc:
            num += visit(v)
        return num
    else:
        return 0

def main(filename):
    with open(filename, encoding='utf-8') as f:
        doc = json.loads(f.read())
    print(visit(doc))

class Test(unittest.TestCase):

    def test_visit(self):
        self.assertEqual(1, visit(1))
        self.assertEqual(0, visit(""))
        self.assertEqual(3, visit([1, "", 2]))
        self.assertEqual(3, visit({ 'a': 1, 'b': "", 'c': 2 }))
        self.assertEqual(6, visit({ 'a': 1, 'b': [1, "", 2], 'c': 2 }))
        self.assertEqual(3, visit([ 1, { 'a': 1, 'b': 'red', 'c': 2 }, 2]))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
