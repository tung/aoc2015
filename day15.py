#!/usr/bin/env python3

"""
# Advent of Code - Day 15: Science for Hungry People (Part 1)

Enhance cookie recipe with ingredients; optimize for score.
"""

from collections import namedtuple
import sys
import unittest

NUM_PROPS = 4
Ingredient = namedtuple('Ingredient', ['props'])

def parse_ingredient(line):
    global NUM_PROPS
    props = list()
    tokens = line.strip().split()
    assert len(tokens) == 11
    for i in [2, 4, 6, 8]:
        props.append(int(tokens[i].removesuffix(',')))
    assert len(props) == NUM_PROPS
    return Ingredient(props)

def score(ingredients, recipe):
    global NUM_PROPS
    assert len(ingredients) == len(recipe)
    total = 1
    for p in range(NUM_PROPS):
        subtotal = 0
        for i in range(len(recipe)):
            subtotal += recipe[i] * ingredients[i].props[p]
        total *= max(0, subtotal)
    return total

def max_score(ingredients):
    best_score = 0
    curr_recipes = set()
    prev_recipes = set()
    prev_recipes.add(tuple(0 for _ in range(len(ingredients))))
    for _ in range(100):
        while len(prev_recipes) > 0:
            prev_recipe = prev_recipes.pop()
            for ingr in range(len(ingredients)):
                curr_recipe = tuple(prev_recipe[i] + (1 if i == ingr else 0) \
                    for i in range(len(ingredients)))
                curr_score = score(ingredients, curr_recipe)
                if curr_score < best_score:
                    continue
                elif curr_score > best_score:
                    best_score = curr_score
                    curr_recipes.clear()
                curr_recipes.add(curr_recipe)
        curr_recipes, prev_recipes = prev_recipes, curr_recipes
    return best_score

def main(path):
    with open(path, encoding='utf-8') as file:
        ingredients = [parse_ingredient(line) for line in file]
    print(max_score(ingredients))

class Test(unittest.TestCase):

    def setUp(self):
        lines = [
            'Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8\n',
            'Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3\n',
        ]
        self.ingredients = [parse_ingredient(l) for l in lines]

    def test_parse_ingredient(self):
        self.assertEqual([-1, -2, 6, 3], self.ingredients[0].props)
        self.assertEqual([2, 3, -2, -1], self.ingredients[1].props)

    def test_score(self):
        self.assertEqual(62842880, score(self.ingredients, [44, 56]))

    def test_max_score(self):
        self.assertEqual(62842880, max_score(self.ingredients))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
