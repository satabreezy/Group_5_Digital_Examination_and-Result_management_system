
import psycopg2


def create_connection():
    try:
        connection = psycopg2.connect(
            host="localhost",
            database="student_management_db",
            user="postgres",
            password="souare836",
            port="1234"
        )

        print("Database connected successfully!")
        return connection

    except psycopg2.Error as error:
        print("Database connection failed:", error)
        return None


# =========================
# STUDENT FUNCTIONS
# =========================

def save_student(student):
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO students
                (first_name, last_name, email, gender, phone, department, course)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING student_id;
            """

            values = (
                student.first_name,
                student.last_name,
                student.email,
                student.gender,
                student.phone,
                student.department,
                student.course
            )

            cursor.execute(query, values)
            student_id = cursor.fetchone()[0]

            connection.commit()

            cursor.close()
            connection.close()

            print("Student saved successfully!")
            return student_id

        except psycopg2.Error as error:
            connection.rollback()
            print("Error saving student:", error)
            connection.close()
            return None

    return None


def get_all_students_from_db():
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM students ORDER BY student_id")
            students = cursor.fetchall()

            cursor.close()
            connection.close()
            return students

        except psycopg2.Error as error:
            print("Error retrieving students:", error)
            connection.close()
            return []

    return []


def search_student_in_db(student_id):
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT * FROM students WHERE student_id = %s",
                (student_id,)
            )

            student = cursor.fetchone()

            cursor.close()
            connection.close()
            return student

        except psycopg2.Error as error:
            print("Error searching for student:", error)
            connection.close()
            return None

    return None


def update_student_in_db(student_id, email, phone):
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()

            query = """
                UPDATE students
                SET email = %s, phone = %s
                WHERE student_id = %s
            """

            cursor.execute(query, (email, phone, student_id))
            connection.commit()

            print(
                "Student updated successfully!"
                if cursor.rowcount > 0
                else "Student not found!"
            )

            cursor.close()
            connection.close()

        except psycopg2.Error as error:
            connection.rollback()
            print("Error updating student:", error)
            connection.close()


def delete_student_from_db(student_id):
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM students WHERE student_id = %s",
                (student_id,)
            )

            connection.commit()

            print(
                "Student deleted successfully!"
                if cursor.rowcount > 0
                else "Student not found!"
            )

            cursor.close()
            connection.close()

        except psycopg2.Error as error:
            connection.rollback()
            print("Error deleting student:", error)
            connection.close()


# =========================
# EXAMINATION FUNCTIONS
# =========================

def save_exam(exam):
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO exams
                (exam_name, course, exam_date, total_marks)
                VALUES (%s, %s, %s, %s)
                RETURNING exam_id;
            """

            values = (
                exam.exam_name,
                exam.course,
                exam.exam_date,
                exam.total_marks
            )

            cursor.execute(query, values)
            exam_id = cursor.fetchone()[0]

            connection.commit()

            cursor.close()
            connection.close()

            print("Examination saved successfully!")
            return exam_id

        except psycopg2.Error as error:
            connection.rollback()
            print("Error saving examination:", error)
            connection.close()
            return None

    return None


def get_all_exams_from_db():
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM exams ORDER BY exam_id"
            )

            exams = cursor.fetchall()

            cursor.close()
            connection.close()

            return exams

        except psycopg2.Error as error:
            print("Error retrieving examinations:", error)
            connection.close()
            return []

    return []


# =========================
# RESULTS FUNCTIONS
# =========================

def calculate_grade(marks):
    if marks >= 70:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"


def save_result(student_id, exam_id, marks_obtained):
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT total_marks FROM exams WHERE exam_id = %s",
                (exam_id,)
            )

            exam = cursor.fetchone()

            if exam is None:
                print("Examination not found!")
                cursor.close()
                connection.close()
                return None

            total_marks = exam[0]

            if marks_obtained < 0 or marks_obtained > total_marks:
                print(
                    "Marks must be between 0 and the total "
                    "examination marks!"
                )
                cursor.close()
                connection.close()
                return None

            percentage = (marks_obtained / total_marks) * 100
            grade = calculate_grade(percentage)

            query = """
                INSERT INTO results
                (student_id, exam_id, marks_obtained, grade)
                VALUES (%s, %s, %s, %s)
                RETURNING result_id;
            """

            cursor.execute(
                query,
                (student_id, exam_id, marks_obtained, grade)
            )

            result_id = cursor.fetchone()[0]

            connection.commit()

            cursor.close()
            connection.close()

            print("Result saved successfully!")
            return result_id

        except psycopg2.Error as error:
            connection.rollback()
            print("Error saving result:", error)
            connection.close()
            return None

    return None


def get_all_results_from_db():
    connection = create_connection()

    if connection:
        try:
            cursor = connection.cursor()

            query = """
                SELECT
                    results.result_id,
                    students.student_id,
                    students.first_name,
                    students.last_name,
                    exams.exam_id,
                    exams.exam_name,
                    exams.course,
                    results.marks_obtained,
                    results.grade
                FROM results
                JOIN students
                    ON results.student_id = students.student_id
                JOIN exams
                    ON results.exam_id = exams.exam_id
                ORDER BY results.result_id;
            """

            cursor.execute(query)
            results = cursor.fetchall()

            cursor.close()
            connection.close()

            return results

        except psycopg2.Error as error:
            print("Error retrieving results:", error)
            connection.close()
            return []

    return []
