#!/usr/bin/env python3

"""
# Advent of Code - Day 22: Wizard Simulator 20XX (Part 2)

Wizard vs. boss turn-based RPG combat simulation; least mana to win fight.
New condition: player loses 1 HP at the start of player turns.
"""

from collections import namedtuple
from heapq import heappush, heappop
import sys
import unittest

State = namedtuple('State', ['mana_spent', 'player_turn', 'player_hp',
    'player_mana', 'boss_hp', 'boss_damage', 'shield', 'poison', 'recharge'])

def combat_sim(mana_spent, player_turn, player_hp, player_mana,
        boss_hp, boss_damage, shield, poison, recharge):
    if player_turn:
        player_hp -= 1
        if player_hp <= 0:
            return
    shield_effect = False
    if shield > 0:
        shield -= 1
        shield_effect = True
    if poison > 0:
        poison -= 1
        boss_hp -= 3
    if recharge > 0:
        recharge -= 1
        player_mana += 101
    if boss_hp <= 0:
        yield State(mana_spent, player_turn, player_hp, player_mana, boss_hp,
            boss_damage, shield, poison, recharge)
        return
    if player_turn:
        if player_mana >= 53: # magic missile: 53 mana, 4 damage
            yield State(mana_spent + 53, False, player_hp, player_mana - 53,
                boss_hp - 4, boss_damage, shield, poison, recharge)
        if player_mana >= 73: # drain: 73 mana, 2 damage, 2 healing
            yield State(mana_spent + 73, False, player_hp + 2,
                player_mana - 73, boss_hp - 2, boss_damage, shield, poison,
                recharge)
        if player_mana >= 113 and shield == 0: # shield: 113 mana, 7 armor for 6 turns
            yield State(mana_spent + 113, False, player_hp, player_mana - 113,
                boss_hp, boss_damage, 6, poison, recharge)
        if player_mana >= 173 and poison == 0: # poison: 173 mana, 3 damage/turn for 6 turns
            yield State(mana_spent + 173, False, player_hp, player_mana - 173,
                boss_hp, boss_damage, shield, 6, recharge)
        if player_mana >= 229 and recharge == 0: # recharge: 229 mana, 101 mana/turn for 5 turns
            yield State(mana_spent + 229, False, player_hp, player_mana - 229,
                boss_hp, boss_damage, shield, poison, 5)
    else:
        player_hp -= max(1, boss_damage - (7 if shield_effect else 0))
        if player_hp > 0:
            yield State(mana_spent, True, player_hp, player_mana, boss_hp,
                boss_damage, shield, poison, recharge)

def min_mana_to_win(boss_hp, boss_damage):
    frontier = [State(0, True, 50, 500, boss_hp, boss_damage, 0, 0, 0)]
    while len(frontier) > 0:
        current = heappop(frontier)
        if current.boss_hp <= 0:
            return current.mana_spent
        for nxt in combat_sim(*current):
            heappush(frontier, nxt)
    return None

def parse_input(lines):
    assert len(lines) == 2
    tokens = [l.split(': ') for l in lines]
    assert tokens[0][0] == 'Hit Points'
    assert tokens[1][0] == 'Damage'
    boss_hp = int(tokens[0][1])
    boss_damage = int(tokens[1][1])
    return boss_hp, boss_damage

def main(path):
    with open(path, encoding='utf-8') as file:
        lines = [line for line in file]
    boss_hp, boss_damage = parse_input(lines)
    print(min_mana_to_win(boss_hp, boss_damage))

class Test(unittest.TestCase):

    def test_parse_input(self):
        boss_hp, boss_damage = parse_input(['Hit Points: 13\n', 'Damage: 8\n'])
        self.assertEqual(13, boss_hp)
        self.assertEqual(8, boss_damage)

    def test_player_mana_zero(self):
        y = [x for x in combat_sim(*State(0, True, 50, 0, 40, 9, 0, 0, 0))]
        self.assertEqual(0, len(y))

    def test_magic_missile(self):
        y = [x for x in combat_sim(*State(0, True, 50, 53, 40, 9, 0, 0, 0))]
        self.assertEqual(1, len(y))
        j = y[0]
        self.assertEqual(53, j.mana_spent)
        self.assertFalse(j.player_turn)
        self.assertEqual(0, j.player_mana)
        self.assertEqual(36, j.boss_hp)

    def test_drain(self):
        y = [x for x in combat_sim(*State(0, True, 50, 73, 40, 9, 0, 0, 0))]
        self.assertGreaterEqual(len(y), 1)
        for i in y:
            if i.mana_spent == 73:
                j = i
                break
        else:
            self.fail(msg='drain')
        self.assertFalse(j.player_turn)
        self.assertEqual(0, j.player_mana)
        self.assertEqual(52, j.player_hp)
        self.assertEqual(38, j.boss_hp)

    def test_shield_cast(self):
        y = [x for x in combat_sim(*State(0, True, 50, 113, 40, 9, 0, 0, 0))]
        self.assertGreaterEqual(len(y), 1)
        for i in y:
            if i.mana_spent == 113:
                j = i
                break
        else:
            self.fail(msg='shield')
        self.assertFalse(j.player_turn)
        self.assertEqual(0, j.player_mana)
        self.assertEqual(6, j.shield)

    def test_shield_effect(self):
        y = [x for x in combat_sim(*State(0, False, 50, 10, 40, 9, 1, 0, 0))]
        self.assertEqual(1, len(y))
        j = y[0]
        self.assertTrue(j.player_turn)
        self.assertEqual(48, j.player_hp)

    def test_poison_cast(self):
        y = [x for x in combat_sim(*State(0, True, 50, 173, 40, 9, 0, 0, 0))]
        self.assertGreaterEqual(len(y), 1)
        for i in y:
            if i.mana_spent == 173:
                j = i
                break
        else:
            self.fail(msg='poison')
        self.assertFalse(j.player_turn)
        self.assertEqual(0, j.player_mana)
        self.assertEqual(6, j.poison)

    def test_poison_effect(self):
        y = [x for x in combat_sim(*State(0, False, 50, 10, 40, 9, 0, 1, 0))]
        self.assertEqual(1, len(y))
        j = y[0]
        self.assertTrue(j.player_turn)
        self.assertEqual(37, j.boss_hp)

    def test_poison_win(self):
        y = [x for x in combat_sim(*State(0, False, 50, 10, 3, 9, 0, 1, 0))]
        self.assertEqual(1, len(y))
        j = y[0]
        self.assertEqual(50, j.player_hp)
        self.assertEqual(0, j.boss_hp)

    def test_recharge_cast(self):
        y = [x for x in combat_sim(*State(0, True, 50, 229, 40, 9, 0, 0, 0))]
        self.assertGreaterEqual(len(y), 1)
        for i in y:
            if i.mana_spent == 229:
                j = i
                break
        else:
            self.fail(msg='recharge')
        self.assertFalse(j.player_turn)
        self.assertEqual(0, j.player_mana)
        self.assertEqual(5, j.recharge)

    def test_recharge_effect(self):
        y = [x for x in combat_sim(*State(0, False, 50, 0, 40, 9, 0, 0, 1))]
        self.assertEqual(1, len(y))
        j = y[0]
        self.assertEqual(101, j.player_mana)

    def test_boss_damage(self):
        y = [x for x in combat_sim(*State(0, False, 50, 20, 40, 9, 0, 0, 0))]
        self.assertEqual(1, len(y))
        j = y[0]
        self.assertTrue(j.player_turn)
        self.assertEqual(41, j.player_hp)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        unittest.main()
    elif len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} [input]', file=sys.stderr)
        sys.exit(1)
    else:
        main(sys.argv[1])
