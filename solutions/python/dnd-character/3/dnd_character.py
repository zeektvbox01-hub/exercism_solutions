from random import randint
from math import floor

class Character:

    strength = None
    dexterity = None
    constitution = None
    intelligence = None
    wisdom = None
    charisma = None
    hitpoints = None
    
    def __init__(self):
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()
        self.hitpoints = 10 + modifier(self.constitution)

    def ability(self):
        rolls = [randint(1, 6) for _ in range(4)]
        return sum(sorted(rolls)[1:])
        

def modifier(value):
    return floor((value - 10) / 2)