
class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_all_students(self):
        return self.students

    def search_student(self, student_id):
        for student in self.students:
            if student.get_student_id() == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.search_student(student_id)

        if student:
            self.students.remove(student)
            return True

        return False

    def get_student_records(self):
        records = []

        for student in self.students:
            records.append(student.display_details())

        return records
