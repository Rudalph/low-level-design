from abc import ABC, abstractmethod

class Employee:
    # def __init__(self):
    #     self.id = None
    #     self.name = None
    #     self.age = None
    #     self.email = None
    #     self.department = None
    #     self.salary = None
        
    def __init__(self, id, name, age, email, dept, sal):
        self.id = id
        self.name = name
        self.age = age
        self.email = email
        self.department = dept
        self.salary = sal
        
    def get_employee_data(self):
        return {
            'id' : self.id,
            'name' : self.name,
            'age' : self.age,
            'email' : self.email,
            'department' : self.department,
            'salary' : self.salary
        }
        
employee1 = Employee(1, 'Rudalph', 23, 'rudalph@gmail.com', 'Software Engineering', 40000)
employee2 = Employee(2, 'Shruti', 24, 'shruti@gmail.com', 'Data Engineering', 37000)
employee3 = Employee(3, 'Raman', 25, 'raman@gmail.com', 'Software Testing', 60000)

class Database:
    def __init__(self):
        self.storage = {}
    
    def add_employee(self, employee):
        self.storage[employee.id] = {
            'id':employee.id,
            'name':employee.name,
            'age':employee.age,
            'email':employee.email,
            'department' : employee.department,
            'salary' : employee.salary
        }
        
    def remove_employee(self, employee):
        self.storage.pop(employee.id)
        
    def update_employee(self, employee, id, name, age, email, dept, sal):
        self.storage[employee.id] = {
                    'id': id,
                    'name': name,
                    'age': age,
                    'email': email,
                    'department' : dept,
                    'salary' : sal
                }
        
database = Database()

class ViewAllEmployees:
    def __init__(self, database):
        self.database_object = database
    
    def view_all_employees(self):
        for employee in self.database_object.storage.items():
            print(employee)

view = ViewAllEmployees(database)

class SearchEmployee(ABC):
    def __init__(self, database):
        self.database_object = database
    
    @abstractmethod
    def search_by_id(self):
        pass
    
class ManagerSearch(SearchEmployee):
    def search_by_id(self, id):
        return self.database_object.storage[id]
    
manager_search = ManagerSearch(database)

class EmployeeManager:
    def __init__(self, database, view, manager_search):
        self.database_object = database
        self.view_object = view
        self.search_employee_object = manager_search
        
    def add_employee(self, employee):
        self.database_object.add_employee(employee)
        
    def remove_employee(self, employee):
        self.database_object.remove_employee(employee)
        
    def update_employee(self, employee, id, name, age, email, dept, sal):
        self.database_object.update_employee(employee, id, name, age, email, dept, sal)
        
    def view_all_employee(self):
        self.view_object.view_all_employees()
    
    def search_employee(self, id):
        employee = self.search_employee_object.search_by_id(id)
        print(employee)
        
employee_manager = EmployeeManager(database, view, manager_search)
employee_manager.add_employee(employee1)
employee_manager.add_employee(employee2)
employee_manager.add_employee(employee3)

employee_manager.view_all_employee()

employee_manager.remove_employee(employee2)

employee_manager.view_all_employee()

employee_manager.search_employee(3)


        
    


            
        
       