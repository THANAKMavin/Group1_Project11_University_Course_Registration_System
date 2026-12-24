"""                 Vandy Samary                    """

from data_manager import save_registrations
from datetime import datetime
from prerequisite import Prerequisite

class Registration:

    def __init__(self, registration_id, student_id, course_id, semester,
                  academic_year, registration_date, status, grade):
        
        self.__registration_id = registration_id
        self.student_id = student_id
        self.course_id = course_id
        self.semester = semester
        self.academic_year = academic_year
        self.registration_date = registration_date
        self.status = status
        self.grade = grade

    @property
    def registration_id(self):
        return self.__registration_id

    def register_course(self):
        if self.status == "Registered":
            print("This course is already registered.")
        else:
            self.status = "Registered"
            self.grade = ""
            print("Course registered successfully.")

    def drop_course(self):
        if self.status != "Registered":
            print("This course cannot be dropped.")
        else:
            self.status = "Dropped"
            print("Course dropped successfully.")

    def display_info(self):
        print("Registration ID:", self.__registration_id)
        print("Student ID:", self.student_id)
        print("Course ID:", self.course_id)
        print("Semester:", self.semester)
        print("Academic Year:", self.academic_year)
        print("Registration Date:", self.registration_date)
        print("Status:", self.status)
        print("Grade:", self.grade)


def get_next_registration_id(registrations):

    numbers = []

    for registration in registrations:
        registration_id = registration.registration_id

        if registration_id.startswith("R") and registration_id[1:].isdigit():
            numbers.append(int(registration_id[1:]))

    next_number = max(numbers, default=0) + 1

    return f"R{next_number:05d}"

def registration_menu(students, courses, registrations):

    while True:

        print("\n========== REGISTRATION MANAGEMENT ==========")
        print("1. Register Course")
        print("2. Drop Course")
        print("0. Back to Main Menu")
        print("=============================================")

        try:
            choice = int(input("Enter your choice (1-2 or 0 for back to menu): "))

        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            
            while True:
                
                student_id = input("Enter Student ID: ").strip().upper()

                student_found = any(
                    student.student_id == student_id
                    for student in students
                )

                if not student_found:
                    print("Student not found.")
                    break

                course_id = input("Enter Course ID: ").strip().upper()

                course_found = any(
                    course.course_id == course_id
                    for course in courses
                )

                if not course_found:
                    print("Course not found.")
                    break
                
                result, message = Prerequisite.check_prerequisite(
                    student_id, course_id, courses, registrations
                )

                if not result:
                    print(message)
                    break
                
                semester = int(input("Enter semester (1 or 2): "))

                semesters = [1, 2]
                
                if semester not in semesters:
                    print("Invalid semester.")
                    break

                academic_year = input("Enter academic year (e.g. 2026-2027): ").strip()

                if not academic_year:
                    print("Academic year is required.")
                    break

                try:
                    start_year, end_year = academic_year.split("-")

                    if (len(start_year) != 4 or len(end_year) != 4
                            or not start_year.isdigit()
                            or not end_year.isdigit()
                            or int(end_year) != int(start_year) + 1):
                        print("Invalid academic year.")
                        break

                except ValueError:
                    print("Invalid academic year. Example: 2026-2027")
                    break

                registration_date = datetime.today().strftime("%Y-%m-%d")
                print(f"Registration date: {registration_date}")
                
                semester = "Semester " + str(semester).replace("Semester", "").strip()

                # Check duplicate registration
                already_registered = any(
                    registration.student_id == student_id
                    and registration.course_id == course_id
                    and registration.semester == semester
                    and registration.academic_year == academic_year
                    and registration.status == "Registered"
                    for registration in registrations
                )

                if already_registered:
                    print("This course is already registered.")
                    continue

                registration_id = get_next_registration_id(registrations)

                registration = Registration(
                    registration_id,
                    student_id,
                    course_id,
                    semester,
                    academic_year,
                    registration_date,
                    "",
                    ""
                )
                
                registration.register_course()

                registrations.append(registration)
                save_registrations(registrations)

                return "\nCourse registered successfully!"
                
        elif choice == 2:

            registration_id = input("Enter Registration ID: ").strip().upper()

            found = False

            for registration in registrations:

                if registration.registration_id == registration_id:

                    found = True

                    if registration.status == "Registered":

                        registration.drop_course()
                        save_registrations(registrations)

                    else:
                        print("This registration cannot be dropped.")
                    break

            if not found:
                print("Registration not found.")

        elif choice == 0:
            break

        else:
            print("Invalid choice. Please enter from 1 to 2 or 0 for back to menu.")