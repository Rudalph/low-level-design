import copy

class Character:
    def __init__(self, name, weapon, health):
        self.name = name
        self.weapon = weapon
        self.health = health
        
    def clone(self):
        return copy.deepcopy(self)
        
    def display_character(self):
        print(f'Name: {self.name}')
        print(f'Weapon: {self.weapon}')
        print(f'Weapon: {self.health}')
        
print('Character 1')
char1 = Character('A-Star', 'Sword', 100)
char1.display_character()

print('\nCharacter 2')
char2 = char1.clone() # We are not creating another object rather copying 1st object (Cloning the existing object)
char2.name = 'B-Moon' # And changing its varibales
char2.weapon = 'pistol'
char2.health = 50
char2.display_character()