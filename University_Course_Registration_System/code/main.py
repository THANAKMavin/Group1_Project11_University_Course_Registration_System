import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from University_Course_Registration_System.code.data_manager import(
    load_students,
    load_lecturers,
    load_courses,
    load_registrations,
    load_schedules
)

from University_Course_Registration_System.code.university import University
from University_Course_Registration_System.code.student import student_menu
from University_Course_Registration_System.code.course import course_menu
from University_Course_Registration_System.code.lecturer import lecturer_menu
from University_Course_Registration_System.code.registration import registration_menu
from University_Course_Registration_System.code.prerequisite import Prerequisite
from University_Course_Registration_System.code.schedule import Schedule, schedule_menu

def main_menu():
    
    students = load_students()
    lecturers = load_lecturers()
    courses = load_courses()
    registrations = load_registrations()
    schedules = load_schedules()

    for schedule in schedules:

        for course in courses:

            if schedule.course_id == course.course_id:
                course.add_schedule(schedule)
                break

    university = University.from_data(
        students,
        courses,
        lecturers,
        registrations,
        schedules
    )
    university.display_summary()
  
    while True:
        print("\n=========================================")
        print("  UNIVERSITY COURSE REGISTRATION SYSTEM")
        print("=========================================")
        print("1. Student Management")
        print("2. Course Management")
        print("3. Lecturer Management")
        print("4. Registration Management")
        print("5. Check Course Prerequisites")
        print("6. Display Student Schedule")
        print("7. Schedule Management")
        print("0. Exit")
        print("=========================================")
        
        try:
            choice = int(input("Enter your choice (1-7 or 0 for exit the program): "))

            if choice == 1:
                student_menu(students)

            elif choice == 2:
                course_menu(courses)

            elif choice == 3:
                lecturer_menu(lecturers)

            elif choice == 4:
                registration_menu(students, courses, registrations)

            elif choice == 5:

                student_id = input("Enter Student ID: ").strip().upper()
                course_id = input("Enter Course ID: ").strip().upper()

                result, message = Prerequisite.check_prerequisite(
                    student_id, course_id, courses, registrations
                )

                print(message)

            elif choice == 6:

                student_id = input("Enter Student ID: ").strip().upper()

                Schedule.display_student_schedule(
                    student_id, registrations, schedules
                )

            elif choice == 7:
                schedule_menu(schedules, courses, lecturers)

            elif choice == 0:
                print("\n\tProgramme is ended. Have a nice day >.<\n")
                break

            else:
                print("Invalid input. Please enter number between 1 to 7 or 0 for exit the progrm.\n")

        except ValueError:
            print("Invalid input. Please enter a number.\n")

main_menu()