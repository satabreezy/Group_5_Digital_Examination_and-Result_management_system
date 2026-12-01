# Digital Examination and Results Management System

## 1. Project Description

The Digital Examination and Results Management System is a Python-based application developed to manage student registration, examinations and academic results.

The system uses Object-Oriented Programming (OOP), PyQt6 for the graphical user interface and PostgreSQL for database management.

It helps administrators manage student records, create examinations, enter examination marks and view students' results.

## 2. Project Objectives

The main objectives are:

- To register and manage student information.
- To search, update and delete student records.
- To create and manage examinations.
- To enter students' examination marks.
- To calculate grades automatically.
- To store and retrieve records using PostgreSQL.
- To demonstrate Object-Oriented Programming concepts.

## 3. Technologies Used

The project was developed using:

- **Python:** Main programming language.
- **PyQt6:** Graphical User Interface (GUI).
- **PostgreSQL:** Database management system.
- **Psycopg2:** Connects Python to PostgreSQL.
- **pgAdmin:** Database administration.
- **Visual Studio Code:** Code editor.

## 4. System Features

The system includes the following features:

1. Administrator Login
2. Add Student
3. View Students
4. Search Student
5. Update Student
6. Delete Student
7. Add Examination
8. View Examinations
9. Enter Examination Marks
10. View Results

## 5. Object-Oriented Programming Concepts

The project demonstrates the four major OOP principles:

### Classes and Objects

Classes such as Person, Student, StudentManager, Exam and Result are used to organize the program.

### Encapsulation

The student ID is protected using a private attribute.

### Inheritance

The Student class inherits from the Person class.

### Polymorphism

The Student class overrides the get_full_name() method inherited from the Person class.

## 6. Data Structures

The project uses:

- **Lists:** To store and manage student objects.
- **Dictionaries:** To organize student, examination and result information.

## 7. Database Design

The project uses a PostgreSQL database named:

`student_management_db`

The database contains three main tables:

- **Students:** Stores student information.
- **Exams:** Stores examination information.
- **Results:** Stores examination marks and grades.

The results table uses foreign keys to connect student records and examination records.

A database VIEW named `result_details` combines student, examination and result information for easier viewing.

## 8. Project Folder Structure

```text
digital_examination_result_system/
│
├── database/
│
├── gui/
│   └── main_window.py
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── student.py
│   ├── student_manager.py
│   ├── exam.py
│   └── result.py
│
├── login.py
├── database.py
├── main.py
├── readme.md
└── requirements.txt
```

## 9. Installation Requirements

Before running the application, install:

- Python
- PostgreSQL
- pgAdmin
- Visual Studio Code

Install the required Python packages using:

```bash
pip install -r requirements.txt
```

## 10. Database Configuration

1. Open PostgreSQL using pgAdmin.
2. Create a database named `student_management_db`.
3. Create the required students, exams and results tables.
4. Configure the database connection in `database.py`.
5. Enter your own PostgreSQL username, password and port in the connection settings.

Do not publish your database password in GitHub.

## 11. How to Run the Application

Open the project folder in Visual Studio Code.

Open the terminal and run:

```bash
python main.py
```

The login screen will appear first.

After successful login, the administrator dashboard will open.

## 12. Login Information

The current demonstration login uses:

- Username: `admin`
- Password: `admin123`

These are hardcoded demonstration credentials, not secure production authentication.

## 13. Grade Calculation

The system calculates grades using the examination percentage.

Formula:

Percentage = (Marks Obtained / Total Marks) × 100

Grading scale:

| Percentage | Grade |
| ---------- | ----- |
| 70–100     | A     |
| 60–69      | B     |
| 50–59      | C     |
| 40–49      | D     |
| Below 40   | F     |

## 14. Testing

The application was tested to confirm that:

- The login screen opens successfully.
- The dashboard opens after successful login.
- Student management functions work.
- Examination management functions work.
- Examination marks can be entered and saved.
- Results can be viewed.
- Grade calculations produce the expected results.

## 15. Future Improvements

Future improvements may include:

- Student login and individual result access.
- Printing and downloading result reports.
- More advanced user authentication.
- Database backup and recovery.
- Additional examination analytics.

## 16. Conclusion

The Digital Examination and Results Management System provides a computerized solution for managing student information, examinations and academic results.

The project demonstrates the practical use of Python, Object-Oriented Programming, PyQt6 and PostgreSQL.

It helps improve the organization, storage and retrieval of examination information.

---

**Project:** Digital Examination and Results Management System

**Department:** Information Technology

**Institution:** Limkokwing University of Creative Technology
