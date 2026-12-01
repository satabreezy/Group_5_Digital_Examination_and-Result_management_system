
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLineEdit,
    QComboBox,
    QMessageBox,
    QDialog,
    QFormLayout,
    QInputDialog,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView
)

from PyQt6.QtCore import Qt

from models.student import Student

from database import (
    save_student as save_student_to_db,
    get_all_students_from_db,
    search_student_in_db,
    update_student_in_db,
    delete_student_from_db,
    save_exam,
    get_all_exams_from_db,
    save_result,
    get_all_results_from_db
)


class ExaminationResultsWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Digital Examination and Results Management System"
        )

        self.setGeometry(100, 100, 1150, 650)

        central_widget = QWidget()
        main_layout = QVBoxLayout()

        # SYSTEM TITLE

        self.title = QLabel(
            "DIGITAL EXAMINATION AND RESULTS MANAGEMENT SYSTEM"
        )

        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet(
            "font-size: 20px; font-weight: bold; padding: 15px;"
        )

        main_layout.addWidget(self.title)

        # MAIN NAVIGATION BUTTONS

        main_nav_layout = QHBoxLayout()

        self.student_page_button = QPushButton("Student Management")
        self.exam_page_button = QPushButton("Examination Management")
        self.result_page_button = QPushButton("Results Management")

        main_buttons = [
            self.student_page_button,
            self.exam_page_button,
            self.result_page_button
        ]

        for button in main_buttons:
            button.setMinimumHeight(45)
            button.setStyleSheet("""
                QPushButton {
                    background-color: #243B55;
                    color: white;
                    font-size: 14px;
                    font-weight: bold;
                    padding: 10px;
                    border-radius: 5px;
                }

                QPushButton:hover {
                    background-color: #456B91;
                }
            """)

            main_nav_layout.addWidget(button)

        main_layout.addLayout(main_nav_layout)

        # SUB-BUTTONS

        self.action_layout = QHBoxLayout()
        main_layout.addLayout(self.action_layout)

        self.student_page_button.clicked.connect(
            self.show_student_page
        )

        self.exam_page_button.clicked.connect(
            self.show_exam_page
        )

        self.result_page_button.clicked.connect(
            self.show_result_page
        )

        # TABLE HEADING

        self.table_title = QLabel("STUDENT RECORDS")

        self.table_title.setStyleSheet(
            "font-size: 16px; font-weight: bold; padding: 10px;"
        )

        main_layout.addWidget(self.table_title)

        # DATA TABLE

        self.table = QTableWidget()

        self.table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.table.setAlternatingRowColors(True)
        self.table.setSortingEnabled(True)
        self.table.verticalHeader().setVisible(False)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        self.table.horizontalHeader().setStretchLastSection(True)

        main_layout.addWidget(self.table)

        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

        # OPEN STUDENT PAGE WHEN SYSTEM STARTS

        self.show_student_page()

    # CLEAR OLD SUB-BUTTONS

    def clear_action_buttons(self):

        while self.action_layout.count():

            item = self.action_layout.takeAt(0)

            widget = item.widget()

            if widget:
                widget.deleteLater()

    # CREATE SUB-BUTTONS

    def add_action_button(self, text, function):

        button = QPushButton(text)
        button.setMinimumHeight(38)

        button.setStyleSheet("""
            QPushButton {
                background-color: #E8EDF3;
                color: #243B55;
                font-size: 13px;
                font-weight: bold;
                padding: 8px;
                border: 1px solid #B8C5D1;
                border-radius: 5px;
            }

            QPushButton:hover {
                background-color: #D1DFEC;
            }
        """)

        button.clicked.connect(function)

        self.action_layout.addWidget(button)

    # STUDENT PAGE

    def show_student_page(self):

        self.clear_action_buttons()

        self.add_action_button(
            "View Students",
            self.refresh_students
        )

        self.add_action_button(
            "Add Student",
            self.add_student
        )

        self.add_action_button(
            "Search Student",
            self.search_student
        )

        self.add_action_button(
            "Update Student",
            self.update_student
        )

        self.add_action_button(
            "Delete Student",
            self.delete_student
        )

        self.refresh_students()

    # EXAMINATION PAGE

    def show_exam_page(self):

        self.clear_action_buttons()

        self.add_action_button(
            "View Examinations",
            self.refresh_exams
        )

        self.add_action_button(
            "Add Examination",
            self.add_exam
        )

        self.refresh_exams()

    # RESULTS PAGE

    def show_result_page(self):

        self.clear_action_buttons()

        self.add_action_button(
            "View Results",
            self.refresh_results
        )

        self.add_action_button(
            "Enter Marks / Add Result",
            self.enter_marks
        )

        self.refresh_results()

    # DISPLAY RECORDS IN TABLE

    def populate_table(self, title, headers, records):

        self.table_title.setText(title)

        self.table.setSortingEnabled(False)

        self.table.clearContents()
        self.table.setRowCount(len(records))
        self.table.setColumnCount(len(headers))

        self.table.setHorizontalHeaderLabels(headers)

        for row_index, record in enumerate(records):

            for column_index, value in enumerate(record):

                item = QTableWidgetItem(
                    str(value) if value is not None else ""
                )

                self.table.setItem(
                    row_index,
                    column_index,
                    item
                )

        self.table.resizeColumnsToContents()
        self.table.setSortingEnabled(True)

    # VIEW STUDENTS

    def refresh_students(self):

        students = get_all_students_from_db()

        headers = [
            "Student ID",
            "First Name",
            "Last Name",
            "Email",
            "Gender",
            "Phone",
            "Department",
            "Course"
        ]

        self.populate_table(
            "STUDENT RECORDS",
            headers,
            students
        )

    # VIEW EXAMINATIONS

    def refresh_exams(self):

        exams = get_all_exams_from_db()

        headers = [
            "Exam ID",
            "Exam Name",
            "Course",
            "Exam Date",
            "Total Marks"
        ]

        self.populate_table(
            "EXAMINATION RECORDS",
            headers,
            exams
        )

    # VIEW RESULTS

    def refresh_results(self):

        results = get_all_results_from_db()

        headers = [
            "Result ID",
            "Student ID",
            "First Name",
            "Last Name",
            "Exam ID",
            "Exam Name",
            "Course",
            "Marks Obtained",
            "Grade"
        ]

        self.populate_table(
            "EXAMINATION RESULTS",
            headers,
            results
        )

    # ADD STUDENT

    def add_student(self):

        dialog = QDialog(self)
        dialog.setWindowTitle("Add New Student")
        dialog.resize(400, 400)

        form_layout = QFormLayout()

        self.first_name_input = QLineEdit()
        self.last_name_input = QLineEdit()
        self.email_input = QLineEdit()

        self.gender_input = QComboBox()
        self.gender_input.addItems(["Male", "Female"])

        self.phone_input = QLineEdit()
        self.department_input = QLineEdit()
        self.course_input = QLineEdit()

        form_layout.addRow("First Name:", self.first_name_input)
        form_layout.addRow("Last Name:", self.last_name_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Gender:", self.gender_input)
        form_layout.addRow("Phone:", self.phone_input)
        form_layout.addRow("Department:", self.department_input)
        form_layout.addRow("Course:", self.course_input)

        save_button = QPushButton("Save Student")

        form_layout.addRow(save_button)

        save_button.clicked.connect(
            lambda: self.save_student(dialog)
        )

        dialog.setLayout(form_layout)
        dialog.exec()

    # SAVE STUDENT

    def save_student(self, dialog):

        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        email = self.email_input.text().strip()
        gender = self.gender_input.currentText()
        phone = self.phone_input.text().strip()
        department = self.department_input.text().strip()
        course = self.course_input.text().strip()

        if not first_name or not last_name or not email:

            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter first name, last name and email."
            )
            return

        student = Student(
            0,
            first_name,
            last_name,
            email,
            gender,
            phone,
            department,
            course
        )

        student_id = save_student_to_db(student)

        if student_id:

            self.refresh_students()

            QMessageBox.information(
                self,
                "Success",
                f"Student saved successfully!\n"
                f"Student ID: {student_id}"
            )

            dialog.accept()

        else:

            QMessageBox.warning(
                self,
                "Error",
                "Could not save student."
            )

    # SEARCH STUDENT

    def search_student(self):

        student_id, ok = QInputDialog.getInt(
            self,
            "Search Student",
            "Enter Student ID:"
        )

        if not ok:
            return

        student = search_student_in_db(student_id)

        if student:

            headers = [
                "Student ID",
                "First Name",
                "Last Name",
                "Email",
                "Gender",
                "Phone",
                "Department",
                "Course"
            ]

            self.populate_table(
                "SEARCH RESULT",
                headers,
                [student]
            )

        else:

            QMessageBox.warning(
                self,
                "Not Found",
                "No student found with that ID."
            )

    # UPDATE STUDENT

    def update_student(self):

        student_id, ok = QInputDialog.getInt(
            self,
            "Update Student",
            "Enter Student ID:"
        )

        if not ok:
            return

        student = search_student_in_db(student_id)

        if not student:

            QMessageBox.warning(
                self,
                "Not Found",
                "No student found with that ID."
            )
            return

        email, email_ok = QInputDialog.getText(
            self,
            "Update Email",
            "Enter new email:",
            text=student[3]
        )

        if not email_ok:
            return

        phone, phone_ok = QInputDialog.getText(
            self,
            "Update Phone",
            "Enter new phone number:",
            text=student[5] or ""
        )

        if not phone_ok:
            return

        if not email.strip():

            QMessageBox.warning(
                self,
                "Invalid Email",
                "Email cannot be empty."
            )
            return

        update_student_in_db(
            student_id,
            email.strip(),
            phone.strip()
        )

        updated_student = search_student_in_db(student_id)

        if updated_student and updated_student[3] == email.strip():

            self.refresh_students()

            QMessageBox.information(
                self,
                "Success",
                "Student updated successfully."
            )

        else:

            QMessageBox.warning(
                self,
                "Error",
                "The student could not be updated."
            )

    # DELETE STUDENT

    def delete_student(self):

        student_id, ok = QInputDialog.getInt(
            self,
            "Delete Student",
            "Enter Student ID:"
        )

        if not ok:
            return

        student = search_student_in_db(student_id)

        if not student:

            QMessageBox.warning(
                self,
                "Not Found",
                "No student found with that ID."
            )
            return

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete "
            f"{student[1]} {student[2]}?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if confirm == QMessageBox.StandardButton.Yes:

            delete_student_from_db(student_id)

            remaining_student = search_student_in_db(student_id)

            if remaining_student is None:

                self.refresh_students()

                QMessageBox.information(
                    self,
                    "Success",
                    "Student deleted successfully."
                )

            else:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Could not delete student. "
                    "The student may have examination results "
                    "linked to their record."
                )

    # ADD EXAMINATION

    def add_exam(self):

        exam_name, ok = QInputDialog.getText(
            self,
            "Add Examination",
            "Enter examination name:"
        )

        if not ok or not exam_name.strip():
            return

        course, ok = QInputDialog.getText(
            self,
            "Add Examination",
            "Enter course name:"
        )

        if not ok or not course.strip():
            return

        exam_date, ok = QInputDialog.getText(
            self,
            "Add Examination",
            "Enter examination date (YYYY-MM-DD):"
        )

        if not ok or not exam_date.strip():
            return

        total_marks, ok = QInputDialog.getInt(
            self,
            "Add Examination",
            "Enter total examination marks:",
            100,
            1,
            100000
        )

        if not ok:
            return

        exam = type("ExamData", (), {
            "exam_name": exam_name.strip(),
            "course": course.strip(),
            "exam_date": exam_date.strip(),
            "total_marks": total_marks
        })()

        exam_id = save_exam(exam)

        if exam_id:

            self.refresh_exams()

            QMessageBox.information(
                self,
                "Success",
                f"Examination saved successfully!\n"
                f"Examination ID: {exam_id}"
            )

        else:

            QMessageBox.warning(
                self,
                "Error",
                "Could not save examination. "
                "Check the examination date and database."
            )

    # ENTER EXAMINATION MARKS

    def enter_marks(self):

        students = get_all_students_from_db()
        exams = get_all_exams_from_db()

        if not students:

            QMessageBox.warning(
                self,
                "No Students",
                "Please add a student before entering marks."
            )
            return

        if not exams:

            QMessageBox.warning(
                self,
                "No Examinations",
                "Please add an examination first."
            )
            return

        student_id, ok = QInputDialog.getInt(
            self,
            "Enter Examination Marks",
            "Enter Student ID:"
        )

        if not ok:
            return

        student = search_student_in_db(student_id)

        if not student:

            QMessageBox.warning(
                self,
                "Student Not Found",
                "No student exists with that ID."
            )
            return

        exam_id, ok = QInputDialog.getInt(
            self,
            "Enter Examination Marks",
            "Enter Examination ID:"
        )

        if not ok:
            return

        selected_exam = None

        for exam in exams:

            if exam[0] == exam_id:
                selected_exam = exam
                break

        if selected_exam is None:

            QMessageBox.warning(
                self,
                "Examination Not Found",
                "No examination exists with that ID."
            )
            return

        marks, ok = QInputDialog.getDouble(
            self,
            "Enter Examination Marks",
            f"Enter marks obtained (maximum {selected_exam[4]}):",
            0,
            0,
            float(selected_exam[4]),
            2
        )

        if not ok:
            return

        result_id = save_result(
            student_id,
            exam_id,
            marks
        )

        if result_id:

            self.refresh_results()

            QMessageBox.information(
                self,
                "Success",
                f"Marks saved successfully!\n"
                f"Result ID: {result_id}"
            )

        else:

            QMessageBox.warning(
                self,
                "Error",
                "Could not save examination marks."
            )


# START APPLICATION

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = ExaminationResultsWindow()
    window.show()

    sys.exit(app.exec())
