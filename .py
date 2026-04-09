class Student:
    id_counter = 1

    def __init__(self, name, course, attendance):
        self.id = Student.id_counter
        Student.id_counter += 1
        self.name = name
        self.course = course
        self.attendance = attendance


class AttendanceSystem:
    def __init__(self):
        self.students = []

    def add_student(self, name, course, attendance):
        student = Student(name, course, attendance)
        self.students.append(student)
        print("Student added with ID:", student.id)

    def update_student(self, student_id):
        for s in self.students:
            if s.id == student_id:
                s.course = input("Enter new course: ")
                s.attendance = float(input("Enter new attendance: "))
                print("Record updated")
                return
        print("Student not found")

    def display_students(self):
        for s in self.students:
            print(s.id, s.name, s.course, str(s.attendance) + "%")

    def average_attendance(self):
        total = 0
        for s in self.students:
            total += s.attendance
        if len(self.students) > 0:
            print("Average attendance:", total / len(self.students))
        else:
            print("No records")




system = AttendanceSystem()

while True:
    print("\n1. Add Student")
    print("2. Update Student")
    print("3. Display Students")
    print("4. Average Attendance")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        course = input("Enter course: ")
        attendance = float(input("Enter attendance: "))
        system.add_student(name, course, attendance)

    elif choice == "2":
        sid = int(input("Enter student ID: "))
        system.update_student(sid)

    elif choice == "3":
        system.display_students()

    elif choice == "4":
        system.average_attendance()

    elif choice == "5":
        break

    else:
        print("Invalid choice")