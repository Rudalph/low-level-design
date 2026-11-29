import copy

class Character:
    def __init__(self, name, weapon, health):
        self.name = name
        self.weapon = weapon
        self.health = health
    
    @classmethod  
    def from_existing(cls, existing_object):
        return cls(
            existing_object.name,
            copy.deepcopy(existing_object.weapon),
            existing_object.health
        )
        
    def display_character(self):
        print(f'Name: {self.name}')
        print(f'Weapon: {self.weapon}')
        print(f'Weapon: {self.health}')
        
print('Character 1')
char1 = Character('A-Star', 'Sword', 100)
char1.display_character()

print('\nCharacter 2')
char2 = Character.from_existing(char1)
char2.name = 'B-Moon'
char2.weapon = 'pistol'
char2.health = 50
char2.display_character()


'''
Difference between Copy Constructor and Clone method

Copy Constructor
- Creates an object using existing object
- Implemented using python class methop

clone Method
- creates an object using current object
- implemented using instance method
'''