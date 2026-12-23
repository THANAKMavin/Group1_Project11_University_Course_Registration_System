"""                 Thanak Mavin                    """
class Prerequisite:

    @staticmethod
    def check_prerequisite(student_id, course_id, courses, registrations):

        selected_course = None

        for course in courses:
            if course.course_id == course_id:
                selected_course = course
                break

        if selected_course is None:
            return False, "Course not found."

        prerequisite_id = selected_course.prerequisite_course_id

        if not prerequisite_id or prerequisite_id.strip() == "":
            return True, "No prerequisite required."

        for registration in registrations:

            if(registration.student_id == student_id
               and registration.course_id == prerequisite_id
               and registration.status.lower() == "completed"):

                grade = registration.grade.strip().upper()

                if grade in ["A", "B", "C", "D"]:
                    return True, "Prerequisite completed successfully."

        return False, "You must pass the prerequisite course first."

    