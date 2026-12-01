
class Result:

    def __init__(self, result_id, student_id, exam_id,
                 marks_obtained, grade, total_marks=100):

        self.result_id = result_id
        self.student_id = student_id
        self.exam_id = exam_id
        self.marks_obtained = marks_obtained
        self.grade = grade
        self.total_marks = total_marks

    def calculate_grade(self):

        if self.total_marks <= 0:
            return "Invalid total marks"

        percentage = (self.marks_obtained / self.total_marks) * 100

        if percentage >= 70:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 50:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "F"

    def display_result(self):

        return {
            "Result ID": self.result_id,
            "Student ID": self.student_id,
            "Exam ID": self.exam_id,
            "Marks": self.marks_obtained,
            "Grade": self.calculate_grade()
        }
