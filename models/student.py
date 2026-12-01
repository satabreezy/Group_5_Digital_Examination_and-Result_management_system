
from models.person import Person


class Student(Person):

    def __init__(self, student_id, first_name,
                 last_name, email, gender,
                 phone, department, course):

        super().__init__(first_name, last_name, email)

        self.__student_id = student_id
        self.gender = gender
        self.phone = phone
        self.department = department
        self.course = course

    # Polymorphism: Method Overriding
    def get_full_name(self):
        return f"Student: {self.first_name} {self.last_name}"

    def get_student_id(self):
        return self.__student_id

    def display_details(self):
        return {
            "Student ID": self.__student_id,
            "Name": self.get_full_name(),
            "Email": self.email,
            "Gender": self.gender,
            "Phone": self.phone,
            "Department": self.department,
            "Course": self.course
        }
