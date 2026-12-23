"""                     Thanak Mavin                    """
import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


# ========== Student ==========
def load_students():

    from University_Course_Registration_System.code.student import Student

    students = []

    with open(DATA_DIR / "students.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            student = Student(
                row["student_id"],
                row["name"],
                row["major"],
                row["email"],
            )
            students.append(student)

    return students

def save_students(students):

    file = None

    try:
        file = open(
            DATA_DIR / "students.csv",
            "w",
            newline="",
            encoding="utf-8-sig"
        )

        fieldnames = ["student_id", "name", "major", "email"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for student in students:
            writer.writerow({
                "student_id": student.student_id,
                "name": student.name,
                "major": student.major,
                "email": student.email
            })

    except OSError as error:
        print("Error saving students:", error)

    finally:
        if file is not None:
            file.close()



# ========== Lecturer ==========
def load_lecturers():

    from University_Course_Registration_System.code.lecturer import Lecturer

    lecturers = []

    with open(DATA_DIR / "lecturers.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            lecturer = Lecturer(
                row["lecturer_id"],
                row["name"],
                row["department"],
                row["email"],
            )
            lecturers.append(lecturer)

    return lecturers


def save_lecturers(lecturers):

    file = None

    try:
        file = open(
            DATA_DIR / "lecturers.csv",
            "w",
            newline="",
            encoding="utf-8-sig"
        )

        fieldnames = ["lecturer_id", "name", "department", "email"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for lecturer in lecturers:
            writer.writerow({
                "lecturer_id": lecturer.lecturer_id,
                "name": lecturer.name,
                "department": lecturer.department,
                "email": lecturer.email
            })

    except OSError as error:
        print("Error saving lecturers:", error)

    finally:
        if file is not None:
            file.close()

   

# ========== Course ==========
def load_courses():

    from University_Course_Registration_System.code.course import Course

    courses = []

    with open(DATA_DIR / "courses.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            course = Course(
                row["course_id"],
                row["course_name"],
                row["department"],
                row["credits"],
                row["prerequisite_course_id"],
                row["description"]
            )
            courses.append(course)

    return courses


def save_courses(courses):

    file = None

    try:
        file = open(
            DATA_DIR / "courses.csv",
            "w",
            newline="",
            encoding="utf-8-sig"
        )

        fieldnames = [
            "course_id",
            "course_name",
            "department",
            "credits",
            "prerequisite_course_id",
            "description"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for course in courses:
            writer.writerow({
                "course_id": course.course_id,
                "course_name": course.course_name,
                "department": course.department,
                "credits": course.credits,
                "prerequisite_course_id": course.prerequisite_course_id,
                "description": course.description
            })

    except OSError as error:
        print("Error saving courses:", error)

    finally:
        if file is not None:
            file.close()



# ========== Registration ==========
def load_registrations():

    from University_Course_Registration_System.code.registration import Registration

    registrations = []

    with open(DATA_DIR / "registrations.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            registration = Registration(
                row["registration_id"],
                row["student_id"],
                row["course_id"],
                row["semester"],
                row["academic_year"],
                row["registration_date"],
                row["status"],
                row["grade"]
            )
            registrations.append(registration)

    return registrations



def save_registrations(registrations):

    file = None

    try:
        file = open(
            DATA_DIR / "registrations.csv",
            "w",
            newline="",
            encoding="utf-8-sig"
        )

        fieldnames = [
            "registration_id",
            "student_id",
            "course_id",
            "semester",
            "academic_year",
            "registration_date",
            "status",
            "grade"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for registration in registrations:
            writer.writerow({
                "registration_id": registration.registration_id,
                "student_id": registration.student_id,
                "course_id": registration.course_id,
                "semester": registration.semester,
                "academic_year": registration.academic_year,
                "registration_date": registration.registration_date,
                "status": registration.status,
                "grade": registration.grade
            })

    except OSError as error:
        print("Error saving registrations:", error)

    finally:
        if file is not None:
            file.close()




# ========== Schedule ==========
def load_schedules():

    from University_Course_Registration_System.code.schedule import Schedule

    schedules = []

    with open(DATA_DIR / "schedules.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            schedule = Schedule(
                row["schedule_id"],
                row["course_id"],
                row["section"],
                row["day"],
                row["start_time"],
                row["end_time"],
                row["room"],
                row["lecturer_id"],
                row["semester"],
                row["academic_year"]
            )
            schedules.append(schedule)

    return schedules



def save_schedules(schedules):

    file = None

    try:
        file = open(
            DATA_DIR / "schedules.csv",
            "w",
            newline="",
            encoding="utf-8-sig"
        )

        fieldnames = [
            "schedule_id",
            "course_id",
            "section",
            "day",
            "start_time",
            "end_time",
            "room",
            "lecturer_id",
            "semester",
            "academic_year"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for schedule in schedules:
            writer.writerow({
                "schedule_id": schedule.schedule_id,
                "course_id": schedule.course_id,
                "section": schedule.section,
                "day": schedule.day,
                "start_time": schedule.start_time,
                "end_time": schedule.end_time,
                "room": schedule.room,
                "lecturer_id": schedule.lecturer_id,
                "semester": schedule.semester,
                "academic_year": schedule.academic_year
            })

    except OSError as error:
        print("Error saving schedules:", error)

    finally:
        if file is not None:
            file.close()
