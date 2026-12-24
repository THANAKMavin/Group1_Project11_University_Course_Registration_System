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
        
        passed = {}
        
        for registration in registrations:
            if (registration.student_id == student_id
                    and registration.status.strip().lower() == "completed"):
                
                grade = registration.grade.strip().upper()
                
                if grade in ["A", "B", "C", "D"]:
                    passed[registration.course_id] = grade
                
        if course_id in passed:
            return False, f"Already completed with grade {passed[course_id]}."

        # Block a course the student is already registered for
        for registration in registrations:
            if (registration.student_id == student_id
                    and registration.course_id == course_id
                    and registration.status.strip().lower() == "registered"):
                return False, "Already registered for this course."
        
        prerequisite_id = (selected_course.prerequisite_course_id or "").strip()

        if not prerequisite_id:
            return True, "No prerequisite required.\n"

        if prerequisite_id in passed:
            return True, "Prerequisite completed successfully.\n"

        return False, f"You must pass {prerequisite_id} first.\n"