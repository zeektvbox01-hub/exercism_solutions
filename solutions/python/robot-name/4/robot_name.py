from string import ascii_uppercase, digits
from random import randint, choices, seed

class Robot:

    name = ""
    
    def __init__(self):
        self.name_generate()

    def reset(self):
        self.name_generate()
        
    def name_generate(self):
        seed()
        name_letters = choices(ascii_uppercase, k=2) + choices(digits, k=3)
        self.name = "".join(name_letters)