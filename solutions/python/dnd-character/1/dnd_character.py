from random import randint
from math import floor

class Character:

    strength = 3
    dexterity = 3
    constitution = 3
    intelligence = 3
    wisdom = 3
    charisma = 3 
    hitpoints = 10
    def __init__(self):
        self.strength = self.ability()
        self.dexerity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()
        self.hitpoints += modifier(self.constitution)

    def ability(self):
        rolls = [randint(1, 6) for number in range(1,4)]
        rolls.remove(min(rolls))
        return sum(rolls)
        

def modifier(value):
    return floor((value - 10) / 2)