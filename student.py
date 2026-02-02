from person import Person

class Student(Person):
    def __init__(self, student_id, name):
        super().__init__(student_id, name)
        self.__courses = []

    def add_course(self, course):
        self.__courses.append(course)

    def get_details(self):
        return f"Student ID: {self._person_id}, Name: {self._name}"