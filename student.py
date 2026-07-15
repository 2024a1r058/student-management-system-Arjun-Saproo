class Student:
    total_students = 0

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        Student.total_students += 1

    def display(self):
        print("Roll No :", self.roll_no)
        print("Name    :", self.name)
        print("Marks   :", self.marks)
        print("Grade   :", Student.calculate_grade(self.marks))

    @staticmethod
    def calculate_grade(marks):
        if marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 40:
            return "D"
        else:
            return "Fail"

    @classmethod
    def get_total_students(cls):
        return cls.total_students


students = []


def add_student():
    roll = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll:
            print("Roll Number already exists.")
            return

    name = input("Enter Name: ")

    marks = float(input("Enter Marks: "))

    if marks < 0 or marks > 100:
        print("Marks should be between 0 and 100.")
        return

    student = Student(roll, name, marks)
    students.append(student)

    print("Student Added Successfully")


def view_students():
    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        student.display()


def search_student():
    roll = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll:
            student.display()
            return

    print("Student Not Found")


def update_marks():
    roll = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll:
            marks = float(input("Enter New Marks: "))

            if 0 <= marks <= 100:
                student.marks = marks
                print("Marks Updated Successfully")
            else:
                print("Invalid Marks")
            return

    print("Student Not Found")


def delete_student():
    roll = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll:
            students.remove(student)
            Student.total_students -= 1
            print("Student Deleted Successfully")
            return

    print("Student Not Found")


def show_topper():
    if len(students) == 0:
        print("No students available.")
        return

    topper = students[0]

    for student in students:
        if student.marks > topper.marks:
            topper = student

    print("\nTopper Details")
    topper.display()


def menu():
    while True:
        print(" Student Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Total Students")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_marks()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            show_topper()

        elif choice == "7":
            print("Total Students:", Student.get_total_students())

        elif choice == "8":
            print("Exiting Program...")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()