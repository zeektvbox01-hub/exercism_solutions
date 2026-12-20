from string import ascii_uppercase
from random import randint, choice, seed

class Robot:

    used_names = set()
    name = ""
    
    def __init__(self):
        self.name = name_generate()

    def reset(self):
        seed()
        self.name = name_generate()
            

def name_generate():
    name_letters = []
    for round in range(1,3):
        name_letters.append(choice(ascii_uppercase))
    for round in range(1,4):
        name_letters.append(str(randint(1,9)))
    return "".join(name_letters)