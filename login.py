
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)

from PyQt6.QtCore import Qt


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login - Digital Examination and Results Management System")
        self.setGeometry(400, 150, 450, 350)

        self.setStyleSheet("""
            QWidget {
                background-color: #f2f2f2;
            }

            QLabel {
                font-size: 15px;
            }

            QLineEdit {
                padding: 10px;
                border: 1px solid gray;
                border-radius: 5px;
                font-size: 14px;
            }

            QPushButton {
                background-color: #1e3a5f;
                color: white;
                padding: 12px;
                border-radius: 5px;
                font-size: 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #294f7c;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel(
            "DIGITAL EXAMINATION\nAND RESULTS MANAGEMENT SYSTEM"
        )

        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #1e3a5f;
            padding: 15px;
        """)

        layout.addWidget(title)

        username_label = QLabel("Username:")
        layout.addWidget(username_label)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter Username")
        layout.addWidget(self.username_input)

        password_label = QLabel("Password:")
        layout.addWidget(password_label)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter Password")
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        layout.addWidget(self.password_input)

        login_button = QPushButton("LOGIN")
        login_button.clicked.connect(self.login)

        layout.addWidget(login_button)

        self.setLayout(layout)

    def login(self):

        username = self.username_input.text().strip()
        password = self.password_input.text()

        if username == "group5" and password == "group5":

            QMessageBox.information(
                self,
                "Login Successful",
                "Welcome to the Digital Examination and Results Management System!"
            )

            from gui.main_window import ExaminationResultsWindow

            self.dashboard = ExaminationResultsWindow()
            self.dashboard.show()

            self.close()

        else:

            QMessageBox.warning(
                self,
                "Login Failed",
                "Incorrect username or password. Please try again."
            )


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec())
