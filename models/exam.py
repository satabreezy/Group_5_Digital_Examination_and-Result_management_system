class Exam:
    def __init__(self, exam_id, exam_name, course, exam_date, total_marks):
        self.exam_id = exam_id
        self.exam_name = exam_name
        self.course = course
        self.exam_date = exam_date
        self.total_marks = total_marks

    def display_exam(self):
        return {
            "Exam ID": self.exam_id,
            "Exam Name": self.exam_name,
            "Course": self.course,
            "Exam Date": self.exam_date,
            "Total Marks": self.total_marks
        }