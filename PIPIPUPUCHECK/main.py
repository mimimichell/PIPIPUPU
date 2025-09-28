import sys
from PyQt5.QtWidgets import QApplication
from ui.main_window import MainWindow
from ui.login_dialog import LoginDialog  # Импортируем LoginDialog
from logic.incident_manager import IncidentManager
from data.incident_repository import IncidentRepository
from data.user_repository import UserRepository #Импортируем UserRepository

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Создаем репозитории
    incident_repository = IncidentRepository()
    user_repository = UserRepository()  # Создаем UserRepository
    incident_manager = IncidentManager(incident_repository)

    # 1.  Создаем и показываем диалог входа
    login_dialog = LoginDialog(user_repository)
    result = login_dialog.exec_()  # Показываем диалог модально

    # 2.  Проверяем результат диалога
    if result == LoginDialog.Accepted:
        # Если вход выполнен успешно, создаем и показываем главное окно
        main_window = MainWindow(incident_manager)
        main_window.show()
        sys.exit(app.exec_())
    else:
        # Если вход не выполнен, закрываем приложение
        sys.exit()