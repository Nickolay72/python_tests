
import json
import requests as rq

import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel

file_name_input = "123456"
site = 'https://api.restful-api.dev/objects'
load_file_name = ""

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        # Создаём виджеты
        self.line_edit = QLineEdit()  # Поле ввода
        self.line_edit1 = QLineEdit()  # Поле ввода
        self.line_edit2 = QLineEdit()  # Поле ввода
        self.line_edit.setPlaceholderText("Введите адрес узла тестирования: ")
        self.line_edit1.setPlaceholderText("Введите требуемое действие:")
        self.line_edit2.setPlaceholderText("Введите имя JSON файла:")

        self.button = QPushButton("Получить и запустить тест")
        self.label = QLabel("Здесь будет результат")

        # Подключаем кнопку к методу обработки
        self.button.clicked.connect(self.get_text)

        # Размещаем всё на окне
        layout = QVBoxLayout()
        layout.addWidget(self.line_edit)
        layout.addWidget(self.line_edit1)
        layout.addWidget(self.line_edit2)
        layout.addWidget(self.button)
        layout.addWidget(self.label)
        self.setLayout(layout)


    def get_text(self):
        # Получаем текст из QLineEdit

        file_name_input = self.line_edit2.text()
        site = self.line_edit.text()
        action = self.line_edit2.text()

        # Выводим в консоль
        print(f"Введённый текст: {site+action}")

        # Отображаем на метке
        self.label.setText(f"Вы ввели: {site+action}")
        first_try = All_tests(site, file_name_input)

        print(first_try.file_data[0]["action"])
        lineN = 0
        response = None
        for line in first_try.file_data:
            print(line)
            match first_try.file_data[lineN]["action"]:
                case "POST":
                     print(first_try.file_data[lineN]["action"])
#                    response = rq.post(site, json=first_try.file_data[lineN]).json()
                case "PATCH":
                      print(first_try.file_data[lineN]["action"])
#                    response = rq.patch(site, json=first_try.file_data[lineN]).json()
                case "GET":
                     print(first_try.file_data[lineN]["action"])
#                    response = rq.get(site, json=first_try.file_data[lineN]).json()
                # case "DELETE":
                #    response = rq.delete(site, json=first_try.file_data[lineN]).json()
                case _:
                    response = "В ответе Ничего нет!"
                    print("Введена некорректноя команда:", first_try.file_data[lineN]["action"])
            # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            print(response)
            lineN = lineN + 1


class All_tests():

    def __init__(self,
                 site_name,
                 load_file_name1):

        self.site_name = site_name
        self.load_file_name = load_file_name1
        self.file_data = self.read_data(self.load_file_name)

        #print("Каков тест: ", self.file_data[1]["id"])


    def read_data(self, js_file):

        try:
            with open(js_file, 'r', encoding="utf-8") as my_file:
                #print("первая проверка", self.file_data)
                return json.load(my_file)
        except FileNotFoundError:
            print(f"Error: The file '{js_file}' was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")


app = QApplication(sys.argv)
window = MyWindow()
window.show()

#input("Введите имя файла с параметрами json для теста: ")
"""
    first_try = All_tests(site, file_name_input)


print(first_try.file_data[0]["action"])
lineN = 0
response = None
for line in first_try.file_data:
    print(line)
    match first_try.file_data[lineN]["action"]:
        case "POST":
            response = rq.post(site, json=first_try.file_data[lineN]).json()
        case "PATCH":
            response = rq.patch(site, json=first_try.file_data[lineN]).json()
        case "GET":
            response = rq.get(site, json=first_try.file_data[lineN]).json()
        #case "DELETE":
        #    response = rq.delete(site, json=first_try.file_data[lineN]).json()
        case _:
            response = "В ответе Ничего нет!"
            print("Введена некорректноя команда:", first_try.file_data[lineN]["action"] )
 #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    print(response)
    lineN=lineN+1
    """



sys.exit(app.exec())


    # for line in self.file_name:

    #     print(line)



