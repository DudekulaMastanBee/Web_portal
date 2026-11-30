
import random


class Teacher:
    def __init__(self):
        self.teachers = {}
        self.students = {}

    def register(self, teacher_id):
        print("\n--- Teacher Registration ---")

        name = input("Enter Teacher Name: ")
        email = input("Enter Teacher Email: ")
        password = input("Create Password: ")
        subject = input("Enter Subject: ")
        no_of_students = int(input("Enter Number of Students: "))

        self.teachers[teacher_id] = {
            "id": teacher_id,
            "name": name,
            "email": email,
            "password": password,
            "subject": subject,
            "no_of_students": no_of_students
        }

        print("\nTeacher Registered Successfully!")

        for i in range(no_of_students):
            print("\nRegister Student", i + 1)
            self.add_student(teacher_id)

    def add_student(self, teacher_id):
        student_id = input("Enter Student ID: ")

        subject = self.teachers[teacher_id]["subject"]

        if student_id not in self.students:
            self.students[student_id] = {
                "id": student_id,
                "name": "",
                "email": "",
                "password": "",
                "registered": False,
                "subjects": {}
            }

        student = self.students[student_id]

        if subject in student["subjects"]:
            print("Student ID already exists for this subject")
            return

        marks = int(input("Enter Marks out of 100: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100")
            return

        student["subjects"][subject] = {
            "marks": marks,
            "teacher_id": teacher_id
        }

        print("Student ID and subject marks added successfully!")

    def teacher_menu(self, teacher_id):
        while True:
            print("\n--- Teacher Dashboard ---")
            print("1. View Students and Marks")
            print("2. Update Student Marks")
            print("3. Logout")

            choice = input("Enter Choice: ")

            if choice == "1":
                self.view_students(teacher_id)

            elif choice == "2":
                self.update_marks(teacher_id)

            elif choice == "3":
                print("Teacher Logged Out")
                break

            else:
                print("Invalid Choice")

    def view_students(self, teacher_id):
        subject = self.teachers[teacher_id]["subject"]

        print("\n--- Student Records ---")

        found = False

        for student_id, student in self.students.items():

            if subject in student["subjects"]:

                if student["subjects"][subject]["teacher_id"] == teacher_id:
                    found = True

                    print("\nStudent ID:", student_id)

                    if student["registered"]:
                        print("Name:", student["name"])
                    else:
                        print("Name: Not Registered")

                    print("Subject:", subject)
                    print("Marks:", student["subjects"][subject]["marks"])

        if not found:
            print("No student records found")

    def update_marks(self, teacher_id):
        student_id = input("Enter Student ID: ")

        subject = self.teachers[teacher_id]["subject"]

        if student_id not in self.students:
            print("Student ID not found")
            return

        student = self.students[student_id]

        if subject not in student["subjects"]:
            print("Student is not registered for this subject")
            return

        if student["subjects"][subject]["teacher_id"] != teacher_id:
            print("This student does not belong to you")
            return

        marks = int(input("Enter New Marks out of 100: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100")
            return

        student["subjects"][subject]["marks"] = marks

        print("Marks Updated Successfully!")


class Student:
    def __init__(self, teacher):
        self.teacher = teacher
        self.test_results = {}

        self.questions = [
            ("What is the output of 2 ** 3?", "8"),
            ("Which keyword is used to define a function?", "def"),
            ("What is the output of 10 % 3?", "1"),
            ("Which data type stores key-value pairs?", "dictionary"),
            ("What is the output of len('Python')?", "6"),
            ("What is the output of 5 // 2?", "2"),
            ("Which keyword is used to create a class?", "class"),
            ("Which loop is used to iterate over a sequence?", "for"),
            ("What is the output of 3 + 4 * 2?", "11"),
            ("Which function is used to display output?", "print")
        ]

    def register(self):
        print("\n--- Student Registration ---")

        student_id = input("Enter Student ID: ")

        if student_id not in self.teacher.students:
            print("Invalid Student ID. Please contact your teacher.")
            return

        student = self.teacher.students[student_id]

        if student["registered"]:
            print("This Student ID is already registered")
            return

        name = input("Enter Name: ")
        email = input("Enter Email: ")
        password = input("Create Password: ")

        student["name"] = name
        student["email"] = email
        student["password"] = password
        student["registered"] = True

        print("Student Registered Successfully!")

    def login(self):
        print("\n--- Student Login ---")

        student_id = input("Enter Student ID: ")
        password = input("Enter Password: ")

        if student_id not in self.teacher.students:
            print("Student ID not found")
            return

        student = self.teacher.students[student_id]

        if not student["registered"]:
            print("Please register first")
            return

        if student["password"] == password:
            print("Login Successful!")
            self.dashboard(student_id)
        else:
            print("Incorrect Password")

    def dashboard(self, student_id):
        student = self.teacher.students[student_id]

        print("\n--- Student Dashboard ---")
        print("Name:", student["name"])
        print("Student ID:", student["id"])

        print("\n--- Subject-wise Results ---")

        total_marks = 0
        total_subjects = len(student["subjects"])

        for subject, details in student["subjects"].items():

            marks = details["marks"]
            percentage = marks

            total_marks += marks

            print("\nSubject:", subject)
            print("Marks:", marks, "/ 100")
            print("Percentage:", percentage, "%")

            if percentage >= 90:
                print("Performance: Excellent")
            elif percentage >= 80:
                print("Performance: Good")
            elif percentage >= 70:
                print("Performance: Need to be Improved")
            else:
                print("Performance: Critical")

        if total_subjects > 0:
            overall_percentage = total_marks / total_subjects

            print("\n--- Overall Performance ---")
            print("Total Marks:", total_marks, "/", total_subjects * 100)
            print("Overall Percentage:", overall_percentage, "%")

        answer = input(
            "\nDo you need a study timetable? (yes/no): "
        )

        if answer.lower() == "yes":
            self.study_timetable()

        answer = input(
            "\nDo you want to take a Python test? (yes/no): "
        )

        if answer.lower() == "yes":
            self.practice_test(student_id)

    def study_timetable(self):
        print("\n--- Study Timetable ---")
        print("6:00 PM - 6:30 PM : Revise Class Notes")
        print("6:30 PM - 7:00 PM : Practice Python")
        print("7:00 PM - 7:15 PM : Break")
        print("7:15 PM - 7:45 PM : Solve Coding Problems")
        print("7:45 PM - 8:00 PM : Review Today's Topics")

    def practice_test(self, student_id):
        print("\n--- Python Practice Test ---")

        selected_questions = random.sample(self.questions, 5)
        score = 0

        for i, question in enumerate(selected_questions, 1):

            print("\nQuestion", i)
            print(question[0])

            answer = input("Your Answer: ")

            if answer.strip().lower() == question[1].lower():
                print("Correct Answer!")
                score += 1
            else:
                print("Wrong Answer!")
                print("Correct Answer:", question[1])

        percentage = score * 20

        print("\n--- Test Result ---")
        print("Score:", score, "/ 5")
        print("Percentage:", percentage, "%")

        if student_id not in self.test_results:
            self.test_results[student_id] = []

        self.test_results[student_id].append({
            "score": score,
            "total": 5,
            "percentage": percentage
        })

        print("Test Result Saved!")


# Main Program

teacher = Teacher()
student = Student(teacher)

while True:
    print("\n==============================")
    print("     WEBPORTAL FOR STUDENTS")
    print("==============================")
    print("1. Teacher")
    print("2. Student")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        teacher_id = input("Enter Teacher ID: ")

        if teacher_id in teacher.teachers:

            password = input("Enter Password: ")

            if teacher.teachers[teacher_id]["password"] == password:
                print("Teacher Login Successful!")
                teacher.teacher_menu(teacher_id)
            else:
                print("Incorrect Password")

        else:
            answer = input(
                "Teacher ID not found. Do you want to register? (yes/no): "
            )

            if answer.lower() == "yes":
                teacher.register(teacher_id)

    elif choice == "2":

        print("\n1. Student Registration")
        print("2. Student Login")

        student_choice = input("Enter Choice: ")

        if student_choice == "1":
            student.register()

        elif student_choice == "2":
            student.login()

        else:
            print("Invalid Choice")

    elif choice == "3":
        print("Thank You for Using WebPortal!")
        break

    else:
        print("Invalid Choice")
