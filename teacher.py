from person import Person

class Teacher(Person):
    def get_details(self):
        return f"Teacher ID: {self._person_id}, Name: {self._name}"