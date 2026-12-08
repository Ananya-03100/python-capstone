from models import Student, Course


class InvalidRollNumberError(Exception):
    """Raised when a student ID is not present in the student list."""
    pass


class AttendanceTracker:
    def __init__(self):
        self.students = {}
        self.courses = {}
        # Required data structure: each student ID stores a list of attendance records.
        self.attendance = {}

    def add_student(self, student_id, name):
        self.students[student_id] = Student(student_id, name)
        self.attendance.setdefault(student_id, [])

    def add_course(self, course_name):
        self.courses[course_name] = Course(course_name)

    def add_record(self, student_id, subject, class_date, status):
        if student_id not in self.students:
            raise InvalidRollNumberError(
                f"Student ID {student_id} was not found."
            )

        status = status.strip().capitalize()
        if status not in ("Present", "Absent"):
            raise ValueError("Status must be Present or Absent.")

        record = {
            "Student_ID": student_id,
            "Student_Name": self.students[student_id].name,
            "Subject": subject,
            "Date": class_date,
            "Status": status
        }

        # Update an existing record for the same student, subject and date.
        for index, old_record in enumerate(self.attendance[student_id]):
            if (old_record["Subject"] == subject
                    and old_record["Date"] == class_date):
                self.attendance[student_id][index] = record
                return

        self.attendance[student_id].append(record)

    def get_all_records(self):
        records = []
        for student_records in self.attendance.values():
            records.extend(student_records)
        return records
