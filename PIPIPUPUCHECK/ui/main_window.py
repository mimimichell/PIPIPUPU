import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel,
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QDialog, QFormLayout, QLineEdit, QComboBox, QMessageBox,
                             QHBoxLayout, QGridLayout)
from PyQt5.QtCore import Qt, QSortFilterProxyModel
from model.incident import Incident
from model.location import Location
from PyQt5.QtGui import QStandardItemModel, QStandardItem


class IncidentForm(QDialog):
    def __init__(self, incident_manager, incident=None, parent=None):
        super().__init__(parent)
        self.incident_manager = incident_manager
        self.incident = incident
        self.setWindowTitle("Регистрация происшествия")
        self.layout = QFormLayout(self)

        self.type_input = QLineEdit()
        self.date_input = QLineEdit()
        self.location_input = QLineEdit()
        self.description_input = QLineEdit()
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["Низкий", "Средний", "Высокий", "Критический"])

        if self.incident:
            self.type_input.setText(self.incident.incident_type)
            self.date_input.setText(self.incident.date_time)
            self.location_input.setText(self.incident.location.address)
            self.description_input.setText(self.incident.description)
            self.priority_combo.setCurrentText(self.incident.priority)
            self.setWindowTitle("Редактирование происшествия")

        self.layout.addRow("Тип:", self.type_input)
        self.layout.addRow("Дата:", self.date_input)
        self.layout.addRow("Местоположение:", self.location_input)
        self.layout.addRow("Описание:", self.description_input)
        self.layout.addRow("Приоритет:", self.priority_combo)

        self.submit_button = QPushButton("Регистрация" if not self.incident else "Сохранить")
        self.submit_button.clicked.connect(self.submit_form)
        self.layout.addRow(self.submit_button)

    def submit_form(self):
        incident_type = self.type_input.text()
        date_time = self.date_input.text()
        location_str = self.location_input.text()
        description = self.description_input.text()
        priority = self.priority_combo.currentText()

        # Create Location object (latitude and longitude are placeholders)
        location = Location(0.0, 0.0, location_str)

        if self.incident: #Редактирование
            self.incident.incident_type = incident_type
            self.incident.date_time = date_time
            self.incident.location = location
            self.incident.description = description
            self.incident.priority = priority

            if self.incident_manager.update_incident(self.incident):
                QMessageBox.information(self, "Успех", "Происшествие успешно обновлено!")
                self.accept()
            else:
                QMessageBox.critical(self, "Ошибка", "Не удалось обновить происшествие.")
        else: # Регистрация
            incident = self.incident_manager.register_incident(incident_type, date_time, location, description, priority)

            if incident:
                QMessageBox.information(self, "Успех", "Происшествие успешно зарегистрировано!")
                self.accept()
            else:
                QMessageBox.critical(self, "Ошибка", "Не удалось зарегистрировать происшествие.")


class MainWindow(QWidget):
    def __init__(self, incident_manager):
        super().__init__()
        self.incident_manager = incident_manager
        self.setWindowTitle("Система управления происшествиями")
        self.setGeometry(100, 100, 800, 600)

        self.layout = QVBoxLayout(self)

        # Кнопки управления (в горизонтальном layout)
        button_layout = QHBoxLayout()

        self.add_incident_button = QPushButton("Зарегистрировать новое происшествие")
        self.add_incident_button.clicked.connect(self.open_incident_form)
        button_layout.addWidget(self.add_incident_button)

        self.edit_incident_button = QPushButton("Редактировать")
        self.edit_incident_button.clicked.connect(self.edit_incident)
        self.edit_incident_button.setEnabled(False)
        button_layout.addWidget(self.edit_incident_button)

        self.delete_incident_button = QPushButton("Удалить")
        self.delete_incident_button.clicked.connect(self.delete_incident)
        self.delete_incident_button.setEnabled(False)
        button_layout.addWidget(self.delete_incident_button)

        self.layout.addLayout(button_layout)


        self.incident_table = QTableWidget()
        self.incident_table.setColumnCount(6)
        self.incident_table.setHorizontalHeaderLabels(["ID", "Тип", "Дата", "Местоположение", "Описание", "Приоритет"])

        # Создаем proxy model для фильтрации и сортировки
        # self.proxy_model = QSortFilterProxyModel()  # Закомментировать
        self.layout.addWidget(self.incident_table)
        self.incident_table.itemSelectionChanged.connect(self.on_incident_selected)

        self.load_incidents()


    def open_incident_form(self):
        form = IncidentForm(self.incident_manager, None, self)
        result = form.exec_()

        if result == QDialog.Accepted:
            self.load_incidents()

    def edit_incident(self):
        selected_row = self.incident_table.currentRow()
        if selected_row >= 0:
            incident_id = int(self.incident_table.item(selected_row, 0).text())
            incident = self.incident_manager.get_incident_by_id(incident_id)
            if incident:
                form = IncidentForm(self.incident_manager, incident, self)
                result = form.exec_()

                if result == QDialog.Accepted:
                    self.load_incidents()
            else:
                QMessageBox.critical(self, "Ошибка", "Происшествие не найдено")

    def delete_incident(self):
        selected_row = self.incident_table.currentRow()
        if selected_row >= 0:
            incident_id = int(self.incident_table.item(selected_row, 0).text())

            reply = QMessageBox.question(self, 'Удаление',
                                           "Вы уверены, что хотите удалить это происшествие?",
                                           QMessageBox.Yes | QMessageBox.No, QMessageBox.No)

            if reply == QMessageBox.Yes:
                self.incident_manager.delete_incident(incident_id)
                self.load_incidents()

    def load_incidents(self):
        print("load_incidents вызывается")
        incidents = self.incident_manager.get_all_incidents()
        print(f"Количество инцидентов в IncidentManager: {len(incidents)}")

        self.incident_table.setRowCount(len(incidents))  # Устанавливаем количество строк в таблице

        for row, incident in enumerate(incidents):
            print(f"Обрабатывается инцидент: {incident}")
            self.incident_table.setItem(row, 0, QTableWidgetItem(str(incident.id)))
            self.incident_table.setItem(row, 1, QTableWidgetItem(incident.incident_type))
            self.incident_table.setItem(row, 2, QTableWidgetItem(incident.date_time))
            self.incident_table.setItem(row, 3, QTableWidgetItem(incident.location.address))
            self.incident_table.setItem(row, 4, QTableWidgetItem(incident.description))
            self.incident_table.setItem(row, 5, QTableWidgetItem(incident.priority))

        # self.proxy_model.setSourceModel(model)
        # self.incident_table.setModel(model)  # Закомментируйте эту строку!

    def on_incident_selected(self):
        selected_row = self.incident_table.currentRow()
        self.edit_incident_button.setEnabled(selected_row >= 0)
        self.delete_incident_button.setEnabled(selected_row >= 0)

