"""                 Vandy Samary                 """
class University:

    def __init__(self, students, courses, lecturers, registrations, schedules): 

        self.students = students
        self.courses = courses
        self.lecturers = lecturers
        self.registrations = registrations
        self.schedules = schedules

    @classmethod
    def from_data(cls, students, courses, lecturers, registrations, schedules):

        return cls(
            students,
            courses,
            lecturers,
            registrations,
            schedules
        )

    def display_summary(self):

        print("\n========== UNIVERSITY SUMMARY ==========")

        print("Total Studnents: ", len(self.students))
        print("Total Courses: ", len(self.courses))
        print("Total Lecturers: ", len(self.lecturers))
        print("Total Registrations: ", len(self.registrations))
        print("Total Schedules: ", len(self.schedules))

        print("=========================================")