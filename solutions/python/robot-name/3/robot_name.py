from string import ascii_uppercase
from random import randint, choices, seed

class Robot:

    name = ""
    
    def __init__(self):
        self.name = name_generate()

    def reset(self):
        seed()
        self.name = name_generate()
            

def name_generate():
    name_letters = choices(ascii_uppercase,k=2)
    for _ in range(1,4):
        name_letters.append(str(randint(1,9)))
    return "".join(name_letters)