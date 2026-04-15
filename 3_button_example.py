import sys
from PyQt6.QtWidgets import *


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Простой калькулятор")

        # Поле для ввода/вывода
        self.display = QLineEdit()
        self.display.setReadOnly(True)

        # Создаем кнопки
        self.btn_1 = QPushButton("1")
        self.btn_2 = QPushButton("2")
        self.btn_3 = QPushButton("3")
        self.btn_plus = QPushButton("+")
        self.btn_equal = QPushButton("=")
        self.btn_clear = QPushButton("C")

        # ПОДКЛЮЧАЕМ КАЖДУЮ КНОПКУ К СВОЕМУ ОБРАБОТЧИКУ
        self.btn_1.clicked.connect(lambda: self.add_digit("1"))
        self.btn_2.clicked.connect(lambda: self.add_digit("2"))
        self.btn_3.clicked.connect(lambda: self.add_digit("3"))
        self.btn_plus.clicked.connect(lambda: self.add_operation("+"))
        self.btn_equal.clicked.connect(self.calculate)
        self.btn_clear.clicked.connect(self.clear_display)

        # Размещение (упрощенно)
        layout = QVBoxLayout()
        layout.addWidget(self.display)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_1)
        buttons_layout.addWidget(self.btn_2)
        buttons_layout.addWidget(self.btn_3)
        buttons_layout.addWidget(self.btn_plus)

        layout.addLayout(buttons_layout)
        layout.addWidget(self.btn_equal)
        layout.addWidget(self.btn_clear)

        self.setLayout(layout)
        self.current_operation = ""

    def add_digit(self, digit):
        # Добавляет цифру в поле ввода
        current = self.display.text()
        self.display.setText(current + digit)

    def add_operation(self, op):
        self.current_operation = op
        self.first_number = self.display.text()
        self.display.clear()

    def calculate(self):
        # Вычисляет результат
        second = float(self.display.text())
        first = float(self.first_number)

        if self.current_operation == "+":
            result = first + second

        self.display.setText(str(result))

    def clear_display(self):
        self.display.clear()
        self.current_operation = ""


app = QApplication(sys.argv)
window = Calculator()
window.show()
sys.exit(app.exec())