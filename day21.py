#!/usr/bin/env python3

"""
# Advent of Code - Day 21: RPG Simulator 20XX (Part 1)

Turn-based player-vs-boss RPG battle simulation; least gold spent to win.
"""

from collections import namedtuple
from itertools import product
from math import ceil
import sys
import unittest

Battler = namedtuple('Battler', ['hp', 'damage', 'armor'])
Equipment = namedtuple('Equipment', ['cost', 'damage', 'armor'])

def turns_to_win(attacker, defender):
    return ceil(defender.hp / max(1, attacker.damage - defender.armor))

def min_cost_to_win(boss):
    weapons = [
        Equipment(8, 4, 0),
        Equipment(10, 5, 0),
        Equipment(25, 6, 0),
        Equipment(40, 7, 0),
        Equipment(74, 8, 0),

        Equipment(8, 4, 0),
        Equipment(10, 5, 0),
        Equipment(25, 6, 0),
        Equipment(40, 7, 0),
        Equipment(74, 8, 0),
    ]
    armors = [
        Equipment(13, 0, 1),
        Equipment(31, 0, 2),
        Equipment(53, 0, 3),
        Equipment(75, 0, 4),
        Equipment(102, 0, 5),
    ]
    rings = [
        Equipment(25, 1, 0),
        Equipment(50, 2, 0),
        Equipment(100, 3, 0),
        Equipment(20, 0, 1),
        Equipment(40, 0, 2),
        Equipment(80, 0, 3),
    ]
    min_cost = sys.maxsize
    weapon_range = range(len(weapons))
    armor_range = range(len(armors) + 1) # len(armors) == no armor
    ring_1_range = range(len(rings) + 1) # len(rings) == no ring
    ring_2_range = range(len(rings) + 1) # len(rings) == no ring
    for (w, a, r1, r2) in product(weapon_range, armor_range, ring_1_range, ring_2_range):
        cost = weapons[w].cost
        player_damage = weapons[w].damage
        player_armor = weapons[w].armor
        if a < len(armors):
            cost += armors[a].cost
            player_damage += armors[a].damage
            player_armor += armors[a].armor
        if r1 < len(rings):
            cost += rings[r1].cost
            player_damage += rings[r1].damage
            player_armor += rings[r1].armor
        if r2 < len(rings) and r2 != r1:
            cost += rings[r2].cost
            player_damage += rings[r2].damage
            player_armor += rings[r2].armor
        player = Battler(100, player_damage, player_armor)
        if cost < min_cost and turns_to_win(player, boss) <= turns_to_win(boss, player):
            min_cost = cost
    return min_cost

def main(path):
    with open(path, encoding='utf-8') as file:
        lines = [line for line in file]
    assert len(lines) == 3
    assert lines[0].startswith('Hit Points: ')
    boss_hp = int(lines[0].strip().split(': ')[1])
    assert lines[1].startswith('Damage: ')
    boss_damage = int(lines[1].strip().split(': ')[1])
    assert lines[2].startswith('Armor: ')
    boss_armor = int(lines[2].strip().split(': ')[1])
    boss = Battler(boss_hp, boss_damage, boss_armor)
    print(min_cost_to_win(boss))

class Test(unittest.TestCase):

    def test_turns_to_win(self):
        player = Battler(8, 5, 5)
        boss = Battler(12, 7, 2)
        self.assertAlmostEqual(4.0, turns_to_win(player, boss))
        self.assertAlmostEqual(4.0, turns_to_win(boss, player))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
