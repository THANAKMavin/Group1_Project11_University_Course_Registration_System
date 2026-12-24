"""                 Tha Sivmey                  """
from person import Person
from data_manager import save_lecturers


class Lecturer(Person):

    def __init__(self,lecturer_id, name, department, email):
        super().__init__(name, email)

        self.__lecturer_id = lecturer_id
        self.department = department

    @property
    def lecturer_id(self):
        return self.__lecturer_id

    def display_info(self):
        print("\n-------------------------------------------")
        print("Lecturer ID:", self.__lecturer_id)
        print("Lecturer Name:", self.name)
        print("Department:", self.department)
        print("Email:", self.email)
        print("-------------------------------------------\n")


def get_next_lecturer_id(lecturers):

    numbers= []

    for lecturer in lecturers:
        lecturer_id = lecturer.lecturer_id

        if lecturer_id.startswith("L") and lecturer_id[1:].isdigit():
            numbers.append(int(lecturer_id[1:]))

    next_number = max(numbers, default=0) + 1

    return f"L{next_number:03d}"

def lecturer_menu(lecturers):

    while True:

        print("\n========== LECTURER MANAGEMENT ==========")
        print("1. Add Lecturer")
        print("2. Display Lecturers")
        print("3. Search Lecturer")
        print("4. Update Lecturer")
        print("0. Back to Main Menu")
        print("=========================================")


        try:
            choice = int(input("Enter your choice (1-4 or 0 for back to menu): "))

        except ValueError:
            print("Invalid input. Please enter a number.\n")
            continue

        if choice == 1:

            lecturer_id = get_next_lecturer_id(lecturers)
            print("Enter lecturer ID: ", lecturer_id)

            name = input("Enter lecturer name: ").strip()
            department = input("Enter department: ").strip()
            email = input("Enter email: ").strip()

            if not name or not department or not email:
                print("All fields are required.")
                continue

            lecturer = Lecturer(
                lecturer_id,
                name,
                department,
                email
            )

            lecturers.append(lecturer)
            lecturers.sort(key=lambda s: s.name.lower())
            save_lecturers(lecturers)

            print("Lecturer added successfully!\n")

        elif choice == 2:

            print("\n" + "=" * 115)
            print("                                   LECTURER LIST")
            print("=" * 115)

            print(f"Total Lecturers: {len(lecturers)}")
            print("-" * 115)

            # Table Header
            print(
                f"{'No.':<6}"
                f"{'Lecturer ID':<15}"
                f"{'Name':<22}"
                f"{'Department':<32}"
                f"{'Email':<40}"
            )

            print("-" * 115)
            
            # Sort lecturers by name
            sorted_lecturers = sorted(lecturers, key=lambda s: s.name.lower())
            
            # Display Lecturer Data
            for index, lecturer in enumerate(lecturers, start=1):

                print(
                    f"{index:<6}"
                    f"{lecturer.lecturer_id:<15}"
                    f"{lecturer.name:<22}"
                    f"{lecturer.department:<32}"
                    f"{lecturer.email:<40}"
                )

            print("=" * 115)

        elif choice == 3:

            lecturer_id = input("Enter Lecturer ID: ").strip().upper()

            found = False

            for lecturer in lecturers:

                if lecturer.lecturer_id == lecturer_id:

                    lecturer.display_info()
                    found = True
                    break

            if not found:
                print("Lecturer not found.")

        elif choice == 4:

            lecturer_id = input("Enter Lecturer ID: ").strip().upper()

            found = False

            for lecturer in lecturers:

                if lecturer.lecturer_id == lecturer_id:
                   
                    print("Press Enter to keep the current information.")

                    name = input("New name: ").strip()
                    department = input("New department: ").strip()
                    email = input("New email: ").strip()

                    if name:
                        lecturer.name = name

                    if department:
                        lecturer.department = department

                    if email:
                        lecturer.email = email

                    save_lecturers(lecturers)

                    print("Lecturer updated successfully!\n")
                    found = True
                    break

            if not found:
                print("Lecturer not found.\n")

        elif choice == 0:
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4 or 0 for back to menu.\n")


