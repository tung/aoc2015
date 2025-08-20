#!/usr/bin/env python3

"""
# Advent of Code - Day 14: Reindeer Olympics (Part 1)

Race reindeer, find the distance travelled by the winner.
"""

from collections import namedtuple
import sys
import unittest

Reindeer = namedtuple('Reindeer', ['speed', 'move_time', 'rest_time'])

def parse_reindeer(line):
    tokens = line.strip().split()
    assert len(tokens) == 15
    return Reindeer(int(tokens[3]), int(tokens[6]), int(tokens[13]))

def race(reindeer, seconds):
    cycle_time = reindeer.move_time + reindeer.rest_time
    moving_time = seconds // cycle_time * reindeer.move_time
    moving_time += min(reindeer.move_time, seconds % cycle_time)
    return moving_time * reindeer.speed

def main(filename):
    reindeers = list()
    with open(filename, encoding='utf-8') as f:
        for line in f:
            reindeers.append(parse_reindeer(line))
    print(max([race(r, 2503) for r in reindeers]))

class Test(unittest.TestCase):

    def setUp(self):
        self.reindeers = []
        self.reindeers.append(parse_reindeer(
            'Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.'))
        self.reindeers.append(parse_reindeer(
            'Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.'))

    def test_parse_reindeer(self):
        self.assertEqual(Reindeer(14, 10, 127), self.reindeers[0])
        self.assertEqual(Reindeer(16, 11, 162), self.reindeers[1])

    def test_race(self):
        self.assertEqual(1120, race(self.reindeers[0], 1000))
        self.assertEqual(1056, race(self.reindeers[1], 1000))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
