import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle('Пример QLineEdit')
window.resize(300, 200)

# Вот что создает QLineEdit() - текстовое поле
text_field = QLineEdit()  # Создает пустое поле для ввода

# Можно сразу задать текст
text_field_with_text = QLineEdit("Начальный текст")

# Можно добавить подсказку (серый текст, который исчезает при вводе)
text_field_with_hint = QLineEdit()
text_field_with_hint.setPlaceholderText("Введите текст здесь...")

# Размещаем поля
layout = QVBoxLayout()
layout.addWidget(text_field)
layout.addWidget(text_field_with_text)
layout.addWidget(text_field_with_hint)
window.setLayout(layout)

window.show()
sys.exit(app.exec())