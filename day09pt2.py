#!/usr/bin/env python3

"""
# Advent of Code - Day 9: All in a Single Night (Part 2)

Longest distance for Santa to travel to every place once.
"""

import sys
import unittest

class Parser:

    def __init__(self):
        self.places_to_indices = {}
        self.next_index = 0
        self.distances = {}

    def index_from_place(self, place):
        if place not in self.places_to_indices:
            self.places_to_indices[place] = self.next_index
            self.next_index += 1
        return self.places_to_indices[place]

    def parse_line(self, line):
        tokens = line.split()
        place_1 = self.index_from_place(tokens[0])
        place_2 = self.index_from_place(tokens[2])
        place_pair = (1 << place_1) | (1 << place_2)
        self.distances[place_pair] = int(tokens[4])

def longest_distance_aux(distances, num_places, visited, current):
    if visited == (1 << num_places) - 1:
        return 0
    max_dist = 0
    for i in range(num_places):
        if visited & (1 << i) == 0:
            current_bit = 1 << current
            next_bit = 1 << i
            dist = distances[current_bit | next_bit] + \
                longest_distance_aux(distances, num_places, visited | next_bit, i)
            if dist > max_dist:
                max_dist = dist
    return max_dist

def longest_distance(distances, num_places):
    max_dist = 0
    for i in range(num_places):
        dist = longest_distance_aux(distances, num_places, 1 << i, i)
        if dist > max_dist:
            max_dist = dist
    return max_dist

def main(filename):
    p = Parser()
    with open(filename, encoding='utf-8') as f:
        for line in f:
            p.parse_line(line)
    print(longest_distance(p.distances, p.next_index))

class Test(unittest.TestCase):

    def test_example(self):
        p = Parser()
        p.parse_line('London to Dublin = 464')
        p.parse_line('London to Belfast = 518')
        p.parse_line('Dublin to Belfast = 141')
        self.assertEqual(0, p.places_to_indices['London'])
        self.assertEqual(1, p.places_to_indices['Dublin'])
        self.assertEqual(2, p.places_to_indices['Belfast'])
        self.assertEqual(464, p.distances[(1 << 0) | (1 << 1)])
        self.assertEqual(518, p.distances[(1 << 0) | (1 << 2)])
        self.assertEqual(141, p.distances[(1 << 1) | (1 << 2)])
        self.assertEqual(982, longest_distance(p.distances, p.next_index))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
