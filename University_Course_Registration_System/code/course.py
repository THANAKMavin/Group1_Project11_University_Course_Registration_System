"""                 That Sokmengly                  """
from data_manager import save_courses

class Course:
    
    def __init__(self, course_id, course_name, department, 
                 credits, prerequisite_course_id, description):

        try:
            credits = int(credits)
        except (ValueError, TypeError):
            raise ValueError("Credits must be a whole number.")

        if credits <= 0:
            raise ValueError("Credits must be greater than zero.")

        
        self.__course_id = course_id
        self.course_name = course_name
        self.department = department
        self.credits = credits
        self.prerequisite_course_id = prerequisite_course_id
        self.description = description
        self.schedules = []

    @property
    def course_id(self):
        return self.__course_id

    def add_schedule(self, schedule):
        self.schedules.append(schedule)

    def display_info(self):
        print("\n------------------------------------------------------")
        print("Course ID:", self.__course_id)
        print("Course Name:", self.course_name)
        print("Department:", self.department)
        print("Credits:", self.credits)
        print("Prerequisite:", self.prerequisite_course_id)
        print("Description:", self.description)
        print("------------------------------------------------------\n")

def get_next_course_id(courses):

    numbers = []

    for course in courses:
        course_id = course.course_id

        if course_id.startswith("C") and course_id[1:].isdigit():
            numbers.append(int(course_id[1:]))

    next_number = max(numbers, default=0) + 1

    return f"C{next_number:03d}"


def course_menu(courses):

    while True:

        print("\n========== COURSE MANAGEMENT ==========")
        print("1. Add Course")
        print("2. Display Courses")
        print("3. Search Course")
        print("4. Update Course")
        print("0. Back to Main Menu")
        print("========================================")

        try:
            choice = int(input("Enter your choice (1-4 or 0 for back to menu): "))

        except ValueError:
            print("Invalid input. Please enter a number.\n")
            continue

        if choice == 1:

            course_id = get_next_course_id(courses)
            print("Enter course ID: ", course_id)

            course_name = input("Enter course name: ").strip()
            department = input("Enter department: ").strip()
            credits = input("Enter credits: ").strip()
            prerequisite = input("Enter prerequisite course ID (or press Enter for more):").strip().upper()
            description = input("Enter description: ").strip()

            if not course_name  or not department or not description:
                print("Please fill in all required fields.\n")
                continue

            try:
                credits = int(credits)

                if credits <= 0:
                    print("Credits must be greater than zero.\n")
                    continue

            except ValueError:
                print("Credits must be greater than zero.")
                continue

            if prerequisite and not any(
                course.course_id == prerequisite for course in courses
            ):
                print("Prerequisite course does not exist.")
                continue

            course = Course(
                course_id,
                course_name,
                department,
                credits,
                prerequisite,
                description
            )

            courses.append(course)
            courses.sort(key=lambda s: s.course_name.lower())
            save_courses(courses)

            print("Course added successfully!")
            print("Course ID: ", course_id)

        elif choice == 2:

            print("\n" + "=" * 115)
            print("                         COURSE LIST")
            print("=" * 115)

            print(f"Total Courses: {len(courses)}")
            print("-" * 115)

            # Table Header
            print(
                f"{'No.':<5}"
                f"{'Course ID':<15}"
                f"{'Course Name':<30}"
                f"{'Department':<40}"
                f"{'Credits':<10}"
                f"{'Prerequisite':<15}"
            )

            print("-" * 115)

            # Sort the course by name
            sorted_courses = sorted(courses, key=lambda s: s.course_name.lower())            
            
            # Display Course Data
            for index, course in enumerate(courses, start=1):

                prerequisite = course.prerequisite_course_id

                if not prerequisite:
                    prerequisite = "None"

                print(
                    f"{index:<5}"
                    f"{course.course_id:<15}"
                    f"{course.course_name:<30}"
                    f"{course.department:<40}"
                    f"{course.credits:<10}"
                    f"{prerequisite:<15}"
                )

            print("=" * 115)

        elif choice == 3:

            course_id = input("Enter Course ID: ").strip().upper()

            found = False

            for course in courses:
                if course.course_id == course_id:
                    course.display_info()
                    found = True
                    break

            if not found:
                print("Course not found.")

        elif choice == 4:

            course_id = input("Enter Course ID: ").strip().upper()

            found = False

            for course in courses:

                if course.course_id == course_id:

                    found = True

                    print("Press Enter to keep the current information.\n")

                    course_name = input("New course name: ").strip()
                    department = input("New department: ").strip()
                    credits = input("New credits: ").strip()
                    prerequisite = input("New prerequisite (Enter to keep, NONE to remove): ").strip().upper()
                    description = input("New description: ").strip()

                    if credits:
                        try:
                            credits = int(credits)

                            if credits <= 0:
                                print("Credits must be greater than zero.\n")
                                break

                        except ValueError:
                            print("Credits must be a whole number.\n")
                            break

                    if prerequisite and prerequisite != "NONE":

                        if prerequisite == course_id:
                            print("A course cannot be its own prerequisite.\n")
                            break

                        if not any(
                            item.course_id == prerequisite 
                            for item in courses
                        ):
                            print("Prequisite course does not exist.\n")
                            break

                    if course_name:
                        course.course_name = course_name 

                    if department:
                        course.department = department

                    if credits:
                        course.credits = credits

                    if prerequisite == "NONE":
                        course.prerequisite_course_id = ""

                    elif prerequisite:
                        course.prerequisite_course_id = prerequisite

                    if description:
                        course.description = description

                    save_courses(courses)

                    print("Course updated successfully!\n")
                    break

            if not found:
                print("Course not found.\n")

        elif choice == 0:
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4 or 0 for back to menu.\n")

    