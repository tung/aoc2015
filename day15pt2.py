#!/usr/bin/env python3

"""
# Advent of Code - Day 15: Science for Hungry People (Part 2)

Enhance cookie recipe with ingredients; optimize for score, only 500 calories.
"""

from collections import namedtuple
import sys
import unittest

CALORIES = 500
NUM_PROPS = 4
Ingredient = namedtuple('Ingredient', ['props', 'calories'])

def parse_ingredient(line):
    global NUM_PROPS
    props = list()
    tokens = line.strip().split()
    assert len(tokens) == 11
    for i in [2, 4, 6, 8]:
        props.append(int(tokens[i].removesuffix(',')))
    assert len(props) == NUM_PROPS
    return Ingredient(props, int(tokens[10]))

def recipe_calories(ingredients, recipe):
    return sum(ingredients[r].calories * recipe[r] for r in range(len(recipe)))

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
    global CALORIES
    curr_recipes_per_calorie = [set() for _ in range(CALORIES + 1)]
    prev_recipes_per_calorie = [set() for _ in range(CALORIES + 1)]
    prev_recipes_per_calorie[0].add(tuple(0 for _ in range(len(ingredients))))
    for _ in range(100):
        for prev_recipes in prev_recipes_per_calorie:
            while len(prev_recipes) > 0:
                prev_recipe = prev_recipes.pop()
                for i in range(len(ingredients)):
                    curr_recipe = tuple(prev_recipe[r] + (1 if r == i else 0) \
                        for r in range(len(prev_recipe)))
                    curr_recipe_calories = recipe_calories(ingredients, curr_recipe)
                    if curr_recipe_calories >= len(curr_recipes_per_calorie):
                        continue
                    for cr in curr_recipes_per_calorie[curr_recipe_calories]:
                        curr_best_score = score(ingredients, cr)
                        break
                    else:
                        curr_best_score = 0
                    curr_score = score(ingredients, curr_recipe)
                    if curr_score < curr_best_score:
                        continue
                    elif curr_score > curr_best_score:
                        curr_recipes_per_calorie[curr_recipe_calories].clear()
                    curr_recipes_per_calorie[curr_recipe_calories].add(curr_recipe)
        curr_recipes_per_calorie, prev_recipes_per_calorie = \
            prev_recipes_per_calorie, curr_recipes_per_calorie
    for pr in prev_recipes_per_calorie[-1]:
        return score(ingredients, cr)
    return 0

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
        self.assertEqual(8, self.ingredients[0].calories)
        self.assertEqual([2, 3, -2, -1], self.ingredients[1].props)
        self.assertEqual(3, self.ingredients[1].calories)

    def test_recipe_calories(self):
        self.assertEqual(500, recipe_calories(self.ingredients, (40, 60)))

    def test_score(self):
        self.assertEqual(57600000, score(self.ingredients, (40, 60)))

    def test_max_score(self):
        self.assertEqual(57600000, max_score(self.ingredients))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
