class Developer:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def accept(self, visitor):
        visitor.visit_developer(self)


class Manager:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def accept(self, visitor):
        visitor.visit_manager(self)
        

class BonusVisitor:
    def visit_developer(self, developer):
        bonus = developer.salary * 0.20
        print(f"{developer.name} Bonus: {bonus}")

    def visit_manager(self, manager):
        bonus = manager.salary * 0.30
        print(f"{manager.name} Bonus: {bonus}")
        
class ReportVisitor:
    def visit_developer(self, developer):
        print(f"Developer: {developer.name}")
        print(f"Salary: {developer.salary}")

    def visit_manager(self, manager):
        print(f"Manager: {manager.name}")
        print(f"Salary: {manager.salary}")
        
        
developer = Developer("John", 50000)
manager = Manager("Alice", 80000)

bonus_visitor = BonusVisitor()
report_visitor = ReportVisitor()

# Calculate bonuses
developer.accept(bonus_visitor)
manager.accept(bonus_visitor)

# Generate reports
developer.accept(report_visitor)
manager.accept(report_visitor)