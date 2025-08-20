#!/usr/bin/env python3

"""
# Advent of Code - Day 14: Reindeer Olympics (Part 2)

Race reindeer, award points to the lead reindeer each second.
"""

import sys
import unittest

class Reindeer:

    def __init__(self, line):
        tokens = line.strip().split()
        assert len(tokens) == 15
        self.speed = int(tokens[3])
        self.move_time = int(tokens[6])
        self.rest_time = int(tokens[13])
        self.score = 0

    def race(self, seconds):
        cycle_time = self.move_time + self.rest_time
        moving_time = seconds // cycle_time * self.move_time
        moving_time += min(self.move_time, seconds % cycle_time)
        return moving_time * self.speed

def race_with_points(reindeers, seconds):
    for i in range(1, seconds + 1):
        lead_distance = max([r.race(i) for r in reindeers])
        for r in reindeers:
            if r.race(i) == lead_distance:
                r.score += 1

def main(filename):
    reindeers = list()
    with open(filename, encoding='utf-8') as f:
        for line in f:
            reindeers.append(Reindeer(line))
    race_with_points(reindeers, 2503)
    print(max([r.score for r in reindeers]))

class Test(unittest.TestCase):

    def setUp(self):
        self.reindeers = []
        self.reindeers.append(Reindeer(
            'Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.'))
        self.reindeers.append(Reindeer(
            'Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.'))

    def test_parse_reindeer(self):
        self.assertEqual(self.reindeers[0].speed, 14)
        self.assertEqual(self.reindeers[0].move_time, 10)
        self.assertEqual(self.reindeers[0].rest_time, 127)
        self.assertEqual(self.reindeers[0].score, 0)
        self.assertEqual(self.reindeers[1].speed, 16)
        self.assertEqual(self.reindeers[1].move_time, 11)
        self.assertEqual(self.reindeers[1].rest_time, 162)
        self.assertEqual(self.reindeers[1].score, 0)

    def test_race(self):
        self.assertEqual(1120, self.reindeers[0].race(1000))
        self.assertEqual(1056, self.reindeers[1].race(1000))

    def test_example(self):
        race_with_points(self.reindeers, 1000)
        self.assertEqual(312, self.reindeers[0].score)
        self.assertEqual(689, self.reindeers[1].score)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
