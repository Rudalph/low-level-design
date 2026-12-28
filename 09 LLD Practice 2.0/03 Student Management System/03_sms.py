
class Student:
    def __init__(self, id, name, age, email, course):
        self.id = id
        self.name = name
        self.age = age
        self.email = email
        self.course = course

    def get_data(self):
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'email': self.email,
            'course': self.course
        }


class StudentDB:
    def __init__(self):
        self.student_data = {}

    def add_student(self, student):
        if student.id in self.student_data:
            print("Student ID already exists!")
            return

        self.student_data[student.id] = student.get_data()

    def remove_student(self, student):
        if student.id not in self.student_data:
            print("Student not found!")
            return

        self.student_data.pop(student.id)


class Administrator:
    def __init__(self, admin_id, admin_name):
        self.admin_id = admin_id
        self.admin_name = admin_name

    def set_objects(self, database, view, update_student, search_student):
        self.database = database
        self.view = view
        self.update_student_obj = update_student
        self.search_student_obj = search_student

    def add_student(self, student):
        self.database.add_student(student)

    def remove_student(self, student):
        self.database.remove_student(student)

    def search_student(self, id):
        stud = self.search_student_obj.search_student(id)
        print(stud)

    def update_student(self, id, name=None, age=None, email=None, course=None):
        self.update_student_obj.update_student(
            id, name, age, email, course
        )

    def view_students(self):
        self.view.view_students()


class SearchStudent:
    def __init__(self, database):
        self.database = database

    def search_student(self, id):
        if id not in self.database.student_data:
            print("Student not found!")
            return None

        return self.database.student_data[id]


class UpdateStudent:
    def __init__(self, search_student, database):
        self.search_student = search_student
        self.database = database

    def update_student(self, id, name=None, age=None, email=None, course=None):
        student = self.search_student.search_student(id)

        if student is None:
            return

        if name is not None:
            student['name'] = name

        if age is not None:
            student['age'] = age

        if email is not None:
            student['email'] = email

        if course is not None:
            student['course'] = course

        self.database.student_data[id] = student


class View:
    def __init__(self, database):
        self.database = database

    def view_students(self):
        print(self.database.student_data)


# Create 3 students
student1 = Student(1, 'Rudalph', 19, 'gonsalvesrudalph@gmail.com', 'Science')
student2 = Student(2, 'Shruti', 20, 'patilshruti@gmail.com', 'Commerce')
student3 = Student(3, 'Raj', 21, 'rajpandit@gmail.com', 'Arts')

# Create database instance
database = StudentDB()

# Create view, searcher and update instances
view = View(database)
searcher = SearchStudent(database)
update_student = UpdateStudent(searcher, database)

# Create admin and set objects
admin1 = Administrator('admin1', 'admin1')
admin1.set_objects(database, view, update_student, searcher)

# Add students
admin1.add_student(student1)
admin1.add_student(student2)
admin1.add_student(student3)

# View all students
admin1.view_students()

# Remove student and view
admin1.remove_student(student3)
admin1.view_students()

# Search a student
admin1.search_student(1)

# Update a student
admin1.update_student(1, age=22, course='Computer Science')

# View updated student
admin1.search_student(1)
