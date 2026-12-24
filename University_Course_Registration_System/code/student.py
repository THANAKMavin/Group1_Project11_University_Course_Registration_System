"""                 Tha Sivmey                  """
from person import Person
from data_manager import save_students


class Student(Person):

    def __init__(self, student_id, name, major, email):
        super().__init__(name, email)

        self.__student_id = student_id
        self.major = major

    @property
    def student_id(self):
        return self.__student_id

    def display_info(self):
        print("\n---------------------------------")
        print("Student ID:", self.__student_id)
        print("Name:", self.name)
        print("Major:", self.major)
        print("Email:", self.email)
        print("---------------------------------\n")

def get_next_student_id(students):

    numbers = []

    for student in students:
        student_id = student.student_id

        if student_id.startswith("ST") and student_id[2:].isdigit():
            numbers.append(int(student_id[2:]))

    next_number = max(numbers, default=0) + 1

    return f"ST{next_number:03d}"


def student_menu(students):

    while True:

        print("\n========== STUDENT MANAGEMENT ==========")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("0. Back to Main Menu")
        print("=========================================")

        try:
            choice = int(input("Enter your choice (1-4 or 0 for back to menu): "))

        except ValueError:
            print("Invalid input. Please enter a number.\n")
            continue

        if choice == 1:

            student_id = get_next_student_id(students)

            name = input("Enter student name: ").strip()
            major = input("Enter major: ").strip()
            email = input("Enter email: ").strip()

            if not name or not major or not email:
                print("All fields are required.")

            else:
                student = Student(
                    student_id,
                    name,
                    major,
                    email
                )

                students.append(student)
                students.sort(key=lambda s: s.name.lower())
                save_students(students)

                print("Student added successfully!")
                print("Student ID:", student_id)

        elif choice == 2:

            print("\n" + "=" * 105)
            print("                         STUDENT LIST")
            print("=" * 105)

            print(f"Total Students: {len(students)}")
            print("-" * 105)

            # Table Header
            print(
                f"{'No.':<6}"
                f"{'Student ID':<15}"
                f"{'Name':<25}"
                f"{'Major':<30}"
                f"{'Email':<30}"
            )

            print("-" * 105)

            # Sort students by name (A-Z)
            sorted_students = sorted(students, key=lambda s: s.name.lower())

            # Display Student Data
            for index, student in enumerate(students, start=1):

                print(
                    f"{index:<6}"
                    f"{student.student_id:<15}"
                    f"{student.name:<25}"
                    f"{student.major:<30}"
                    f"{student.email:<30}"
                )

            print("=" * 105)

        elif choice == 3:

            student_id = input("Enter Student ID: ").strip().upper()

            found = False

            for student in students:

                if student.student_id == student_id:
                    student.display_info()
                    found = True
                    break

            if not found:
                print("Student not found.")

        elif choice == 4:

            student_id = input("Enter Student ID: ").strip().upper()

            found = False

            for student in students:

                if student.student_id == student_id:

                    print("Press Enter to keep the current information.")

                    name = input("New name: ").strip()
                    major = input("New major: ").strip()
                    email = input("New email: ").strip()

                    if name:
                        student.name = name

                    if major:
                        student.major = major

                    if email:
                        student.email = email

                    save_students(students)

                    print("Student updated successfully!\n")
                    found = True
                    break

            if not found:
                print("Student not found.\n")

        elif choice == 0:
            break

        else:
            print("Invalid choice. Please enter 1-4 or 0 for back to menu.\n")
