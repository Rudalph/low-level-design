import random

class Database:
    def __init__(self):
        self.dicts = {'Rudalph':9608, 'Shruti':9567}
        self.memento = None
        
    def create(self, key, value):
        self.dicts[key] = value
        print('Data Added to Database')
    
    def read(self, key):
        return self.dicts[key]
    
    def update(self, key, value):
        self.dicts[key] = value
        print('Data Updated to Database')
    
    def delete(self, key):
        self.dicts.pop(key)
        
    def create_memento(self):
        self.memento = Memento()
        self.memento.set_state(self.dicts)
    
    def restore_memento(self):
        self.dicts = self.memento.get_state()
    
class Memento:
    def __init__(self):
        self.dicts = None
    
    def set_state(self, dicts):
        self.dicts = dicts.copy()
        
    def get_state(self):
        return self.dicts
    
class CareTaker:
    def __init__(self, database_object):
        self.db = database_object
        
    def beign_transaction(self):
        self.db.create_memento()
        self.db.create('Alroy', 9631)
        arr = [True, False]
        return random.choice(arr)

db = Database()    
care_taker = CareTaker(db)
if care_taker.beign_transaction() == False:
    print('Roll Back Performed')
    db.restore_memento()