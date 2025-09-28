from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt5.QtCore import Qt

class LoginDialog(QDialog):
    def __init__(self, user_repository, parent=None):
        super().__init__(parent)
        self.user_repository = user_repository
        self.setWindowTitle("Вход")
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)

        layout = QVBoxLayout(self)

        self.username_label = QLabel("Имя пользователя:")
        layout.addWidget(self.username_label)
        self.username_input = QLineEdit()
        layout.addWidget(self.username_input)

        self.password_label = QLabel("Пароль:")
        layout.addWidget(self.password_label)
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_input)

        self.login_button = QPushButton("Войти")
        self.login_button.clicked.connect(self.attempt_login)
        layout.addWidget(self.login_button)

    def attempt_login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        user = self.user_repository.get_user_by_username(username)

        if user and user.password == password:
            QMessageBox.information(self, "Вход выполнен успешно", f"Добро пожаловать, {user.full_name}!")
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка входа", "Неверное имя пользователя или пароль.")
            self.password_input.clear()

    def get_username(self):
        return self.username_input.text()