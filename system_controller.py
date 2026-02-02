from student import Student
from data_manager import DataManager
from menu import Menu

class SystemController:
    def __init__(self):
        self.data = DataManager.load_data()

    def run(self):
        while True:
            Menu.show()
            choice = input("Choose: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                DataManager.save_data(self.data)
                break

    def add_student(self):
        sid = input("Student ID: ")
        name = input("Name: ")
        self.data["students"].append({"id": sid, "name": name})

    def view_students(self):
        for s in self.data["students"]:
            print(s["id"], "-", s["name"])