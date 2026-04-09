class Student:
    id_counter = 1  

    def __init__(self, name, course, attendance):
        self.student_id = Student.id_counter
        Student.id_counter += 1

        self.name = name
        self.course = course
        self.attendance = attendance

    def update_details(self, course=None, attendance=None):
        if course:
            self.course = course
        if attendance is not None:
            self.attendance = attendance

    def display(self):
        return f"ID: {self.student_id}, Name: {self.name}, Course: {self.course}, Attendance: {self.attendance}%"


class AttendanceSystem:
    def __init__(self):
        self.students = [] 

    def add_student(self, name, course, attendance):
        student = Student(name, course, attendance)
        self.students.append(student)
        print(f"Student added successfully! ID: {student.student_id}")

    def update_student(self, student_id, course=None, attendance=None):
        for student in self.students:
            if student.student_id == student_id:
                student.update_details(course, attendance)
                print("Student record updated successfully!")
                return
        print("Student not found.")

    def display_all_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n--- Student Records ---")
        for student in self.students:
            print(student.display())

    def calculate_average_attendance(self):
        if not self.students:
            print("No records to calculate average.")
            return 0

        total = sum(student.attendance for student in self.students)
        average = total / len(self.students)
        return average

system = AttendanceSystem()


system.add_student("Walter", "Python Programming", 85)
system.add_student("Jesse", "Data Science", 78)
system.add_student("Hank", "Web Development", 92)
system.display_all_students()
system.update_student(2, attendance=82)
system.display_all_students()
avg = system.calculate_average_attendance()
print(f"\nAverage Attendance: {avg:.2f}%")