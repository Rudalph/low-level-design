import copy

class Character:
    def __init__(self, name, weapon, health):
        self.name = name
        self.weapon = weapon
        self.health = health
        
    def display_character(self):
        print(f'Name: {self.name}')
        print(f'Weapon: {self.weapon}')
        print(f'Weapon: {self.health}')
        
print('Character 1')
char1 = Character('A-Star', 'Sword', 100)
char1.display_character()

print('\nCharacter 2')
char2 = copy.copy(char1) # We are not creating another object rather copying 1st object (Cloning the existing object)
char2.name = 'B-Moon' # And changing its varibales
char2.weapon = 'pistol'
char2.health = 50
char2.display_character()


''' Shallow Copy '''
import copy

class Character:
    def __init__(self, name, weapon, health):
        self.name = name
        self.weapon = weapon
        self.health = health
        
    def display_character(self):
        print(f'Name: {self.name}')
        print(f'Weapon: {self.weapon}')
        print(f'Weapon: {self.health}')
        
print('\nCharacter 1')
char1 = Character('A-Star', ['Sword', 'Knife'], 100)
char1.display_character()
# Here weapon array is ['Sword', 'Knife']

print('\nCharacter 1 and 2 after modification')
char2 = copy.copy(char1) 
char2.name = 'B-Moon'
char2.weapon[1] = 'pistol' 
# Here when weapon array is ['Sword', 'Knife'] -> ['Sword', 'Pistol']
# Its getting changed for both char 1 and char 2: Which is wrong
# So object is getting copied but nested objects like list, dict etc are not getting copied
char2.health = 50

char1.display_character()
char2.display_character()


'''Deep Copy: So the Problem for Shallow Copy is Deep Copy'''

import copy

class Character:
    def __init__(self, name, weapon, health):
        self.name = name
        self.weapon = weapon
        self.health = health
        
    def display_character(self):
        print(f'Name: {self.name}')
        print(f'Weapon: {self.weapon}')
        print(f'Weapon: {self.health}')
        
print('\nCharacter 1')
char1 = Character('A-Star', ['Sword', 'Knife'], 100)
char1.display_character()
# Here weapon array is ['Sword', 'Knife']

print('\nCharacter 1 and 2 after modification')
char2 = copy.deepcopy(char1) 
char2.name = 'B-Moon'
char2.weapon[1] = 'pistol' 
# Here when weapon array is ['Sword', 'Knife'] -> ['Sword', 'Pistol']
# Its not getting changed for both char 1 and char 2: As now the nested objects are also copied
char2.health = 50

char1.display_character()
char2.display_character()