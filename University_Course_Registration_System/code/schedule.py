"""                 That Sokmengly                  """
from University_Course_Registration_System.code.data_manager import save_schedules
from datetime import datetime

class Schedule:

    def __init__(self, schedule_id, course_id, section, day, start_time, 
                 end_time, room, lecturer_id, semester, academic_year):
        
        self.__schedule_id = schedule_id
        self.course_id = course_id
        self.section = section
        self.day = day
        self.start_time = start_time
        self.end_time = end_time
        self.room = room
        self.lecturer_id = lecturer_id
        self.semester = semester
        self.academic_year = academic_year

    @property
    def schedule_id(self):
        return self.__schedule_id

    def display_info(self):
        print("Schedule ID:", self.__schedule_id)
        print("Course ID:", self.course_id)
        print("Section:", self.section)
        print("Day:", self.day)
        print("Time:", self.start_time, "-", self.end_time)
        print("Room:", self.room)
        print("Lecturer ID", self.lecturer_id)
        print("Semester:", self.semester)
        print("Academic Year:", self.academic_year)

    @staticmethod
    def display_student_schedule(student_id, registrations, schedules):
        print("\nStudent Schedule")
        print("================")

        found = False

        for registration in registrations:
            if (registration.student_id == student_id
                    and registration.status == "Registered"):

                found = True
                has_schedule = False

                for schedule in schedules:
                    if (schedule.course_id == registration.course_id
                            and schedule.semester == registration.semester
                            and schedule.academic_year == registration.academic_year):

                        schedule.display_info()
                        print("----------------")
                        has_schedule = True

                if not has_schedule:
                    print("Course ID:", registration.course_id)
                    print("Semester:", registration.semester)
                    print("Academic Year:", registration.academic_year)
                    print("Class time: Not scheduled yet")
                    print("----------------")

        if not found:
            print("No registered courses found.")

def get_next_schedule_id(schedules):

    numbers = []

    for schedule in schedules:

        schedule_id = schedule.schedule_id

        if schedule_id.startswith("SC") and schedule_id[2:].isdigit():
            numbers.append(int(schedule_id[2:]))

    next_number = max(numbers, default=0) + 1

    return f"SC{next_number:03d}"

def schedule_menu(schedules, courses, lecturers):

    while True:

        print("\n========== SCHEDULE MANAGEMENT ==========")
        print("1. Add Schedule")
        print("2. Display Schedules")
        print("3. Search Schedule")
        print("4. Update Schedule")
        print("0. Back to Main Menu")
        print("=========================================")

        try:
            choice = int(input("Enter your choice (1-4 or for back to menu): "))

        except ValueError:
            print("Invalid input. Please enter a number.\n")
            continue

        if choice == 1:

            schedule_id = get_next_schedule_id(schedules)

            course_id = input("Enter Course ID: ").strip().upper()

            course_found = False

            for course in courses:

                if course.course_id == course_id:
                    course_found = True
                    break

            if not course_found:
                print("Course not found.")
                continue

            lecturer_id = input("Enter Lecturer ID: ").strip().upper()

            lecturer_found = False

            for lecturer in lecturers:

                if lecturer.lecturer_id == lecturer_id:
                    lecturer_found = True
                    break

            if not lecturer_found:
                print("Lecturer not found.")
                continue

            section = input("Enter Section: ").strip()
            day = input("Enter Day: ").strip()

            start_time = input("Enter Start Time (HH:MM): ").strip()
            end_time = input("Enter End Time (HH:MM): ").strip()

            try:
                start = datetime.strptime(start_time, "%H:%M")
                end = datetime.strptime(end_time, "%H:%M")

                if end <= start:
                    print("End time must be after start time.")
                    continue

            except ValueError:
                print("Invalid time format. Please use HH:MM.")
                continue

            room = input("Enter Room: ").strip()

            semester = input(
                "Enter Semester (Semester 1 or Semester 2): "
                ).strip()

            if semester not in ["Semester 1", "Semester 2"]:
                print("Invalid semester.")
                continue

            academic_year = input("Enter Academic Year: ").strip()

            if not all([section, day, room, academic_year]):
                print("All fields are required.")
                continue

            schedule = Schedule(
                schedule_id,
                course_id,
                section,
                day,
                start_time,
                end_time,
                room,
                lecturer_id,
                semester,
                academic_year
            )

            schedules.append(schedule)
            schedules.sort(key=lambda s: s.schedule_id.lower())
            course.add_schedule(schedule)
            
            save_schedules(schedules)

            print("Schedule added successfully!")
            print("Schedule ID: ", schedule_id)

        elif choice == 2:

            print("\n" + "=" * 135)
            print("                              SCHEDULE LIST")
            print("=" * 135)

            print(f"Total Schedules: {len(schedules)}")
            print("-" * 135)

            # Table Header
            print(
                f"{'No.':<6}"
                f"{'Schedule ID':<14}"
                f"{'Course ID':<12}"
                f"{'Section':<10}"
                f"{'Day':<14}"
                f"{'Time':<18}"
                f"{'Room':<12}"
                f"{'Lecturer ID':<15}"
                f"{'Semester':<15}"
                f"{'Academic Year':<15}"
            )

            print("-" * 135)

            # Display Schedule Data
            for index, schedule in enumerate(schedules, start=1):

                time = f"{schedule.start_time} - {schedule.end_time}"

                print(
                    f"{index:<6}"
                    f"{schedule.schedule_id:<14}"
                    f"{schedule.course_id:<12}"
                    f"{schedule.section:<10}"
                    f"{schedule.day:<14}"
                    f"{time:<18}"
                    f"{schedule.room:<12}"
                    f"{schedule.lecturer_id:<15}"
                    f"{schedule.semester:<15}"
                    f"{schedule.academic_year:<15}"
                )

            print("=" * 135)

        elif choice == 3:

            schedule_id = input("Enter Schedule ID: ").strip().upper()

            found = False

            for schedule in schedules:

                if schedule.schedule_id == schedule_id:
                    schedule.display_info()
                    found = True
                    break

            if not found:
                print("Schedule not found.")

        elif choice == 4:

            schedule_id = input("Enter Schedule ID: ").strip().upper()

            found = False

            for schedule in schedules:

                if schedule.schedule_id == schedule_id:

                    print("Press Enter to keep the current information.")

                    section = input("New Section: ").strip()
                    day = input("New Day: ").strip()
                    start_time = input("New Start Time (HH:MM): ").strip()
                    end_time = input("New End Time (HH:MM): ").strip()
                    room = input("New Room: ").strip()
                    lecturer_id = input("New Lecturer ID: ").strip().upper()
                    semester = input("New Semester: ").strip()
                    academic_year = input("New Academic Year: ").strip()

                    new_start = start_time if start_time else schedule.start_time
                    new_end = end_time if end_time else schedule.end_time

                    try:
                        start = datetime.strptime(new_start, "%H:%M")
                        end = datetime.strptime(new_end, "%H:%M")

                        if end <= start:
                            print("End time must be after start time.")
                            found = True
                            break

                    except ValueError:
                        print("Invalid time format. Please use HH:MM.")
                        found = True
                        break

                    if lecturer_id:

                        lecturer_found = False

                        for lecturer in lecturers:

                            if lecturer.lecturer_id == lecturer_id:
                                lecturer_found = True
                                break

                        if lecturer_found:
                            schedule.lecturer_id = lecturer_id
                        else:
                            print("Lecturer not found.")
                            found = True
                            break

                    if section:
                        schedule.section = section

                    if day:
                        schedule.day = day

                    schedule.start_time = new_start
                    schedule.end_time = new_end

                    if room:
                        schedule.room = room

                    if semester:

                        if semester in ["Semester 1", "Semester 2"]:
                            schedule.semester = semester
                        else:
                            print("Invalid semester.")
                            found = True
                            break

                    if academic_year:

                        try:
                            start_year, end_year = academic_year.split("-")

                            start_year = int(start_year)
                            end_year = int(end_year)

                            if end_year != start_year + 1:
                                print("Invalid academic year. Example: 2027-2028.")
                                found = True
                                break

                        except ValueError:
                            print("Invalid academic year format. Example: 2027-2028 ")
                            found = True
                            break

                        schedule.academic_year = academic_year

                    save_schedules(schedules)

                    print("Schedule updated successfully!\n")
                    found = True
                    break

            if not found:
                print("Schedule not found.\n")

        elif choice == 0:
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4 or 0 for back to menu.")