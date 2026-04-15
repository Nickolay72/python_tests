import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel


class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        # Создаём виджеты
        self.line_edit = QLineEdit()  # Поле ввода
        self.line_edit1 = QLineEdit()  # Поле ввода
        self.line_edit.setPlaceholderText("Введите адрес узла тестирования: ")
        self.line_edit1.setPlaceholderText("Введите требуемое действие:")

        self.button = QPushButton("Получить текст")
        self.label = QLabel("Здесь будет результат")

        # Подключаем кнопку к методу обработки
        self.button.clicked.connect(self.get_text)

        # Размещаем всё на окне
        layout = QVBoxLayout()
        layout.addWidget(self.line_edit)
        layout.addWidget(self.line_edit1)
        layout.addWidget(self.button)
        layout.addWidget(self.label)
        self.setLayout(layout)


    def get_text(self):
        # Получаем текст из QLineEdit
        text = self.line_edit.text()+self.line_edit1.text()

        # Выводим в консоль
        print(f"Введённый текст: {text}")

        # Отображаем на метке
        self.label.setText(f"Вы ввели: {text}")


app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec())