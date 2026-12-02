class Developer:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        
    def calculate_bonus(self):
        print('Developer Bonus Calculated')

    def generate_report(self):
        print('Developer Report Generated')

    def calculate_tax(self):
        print('Developer TAX calculated')
        
class Manager:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        
    def calculate_bonus(self):
        print('Manager Bonus Calculated')

    def generate_report(self):
        print('Manager Report Generated')

    def calculate_tax(self):
        print('Manager TAX calculated')
        
developer = Developer('Rudalph', 10000000)
developer.calculate_bonus()
developer.generate_report()
developer.calculate_tax()

manager = Manager('Shruti', 1000000)
manager.calculate_bonus()
manager.generate_report()
manager.calculate_tax()