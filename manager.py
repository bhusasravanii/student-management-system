import json
import os
from student import Student


class StudentManager:

    def __init__(self):
        self.filename = "students.json"
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.students = [Student(**student) for student in data]

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump([student.to_dict() for student in self.students], file, indent=4)

    def add_student(self):

        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists.")
                return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        self.students.append(Student(student_id, name, grade))
        self.save_students()

        print("Student Added Successfully.")

    def list_students(self):

        if not self.students:
            print("No student records found.")
            return

        print("\n--------------------------------------")
        print("{:<10} {:<20} {:<10}".format("ID", "Name", "Grade"))
        print("--------------------------------------")

        for student in self.students:
            print("{:<10} {:<20} {:<10}".format(
                student.student_id,
                student.name,
                student.grade
            ))

    def update_student(self):

        student_id = input("Enter Student ID: ")

        for student in self.students:

            if student.student_id == student_id:

                student.name = input("Enter New Name: ")
                student.grade = input("Enter New Grade: ")

                self.save_students()

                print("Student Updated Successfully.")
                return

        print("Student Not Found.")

    def delete_student(self):

        student_id = input("Enter Student ID: ")

        for student in self.students:

            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()

                print("Student Deleted Successfully.")
                return

        print("Student Not Found.")