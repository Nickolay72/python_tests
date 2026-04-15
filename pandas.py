import pandas as pd
import openpyxl

def read_specific_row_excel(filepath, sheet_name=0, row_number=0, has_header=True):
    """
    Читает конкретную строку из Excel файла

    Parameters:
    - filepath: путь к файлу
    - sheet_name: имя или индекс листа (0 - первый лист)
    - row_number: номер строки (0-индексация)
    - has_header: есть ли заголовок
    """
    skip = row_number + (1 if has_header else 0)
    return pd.read_excel(filepath, sheet_name=sheet_name,
                         skiprows=skip, nrows=1,
                         header=0 if has_header else None)

df = pd.read_excel('exc_test.xlsx', sheet_name='Лист1', index_col=0)
# Смотрим первые 5 строк (по умолчанию)
print('1->', df.head(1))


# Смотрим последние 3 строки (можно передать любое число)
print('2->\n',df.tail(1))

print('3-> \n',df.info())

print('4->\n', df.describe())



wb = openpyxl.load_workbook('exc_test.xlsx', read_only=True)
sheet = wb.active
row_5 = [cell.value for cell in sheet[5]]
print('5->\n')
print(row_5)
print('6->\n')


row_3 = pd.read_excel('exc_test.xlsx',  nrows=1)
print(row_3)
row_3 = read_specific_row_excel('exc_test.xlsx', row_number=3, has_header=True)
print(row_3)

print('====================================================')
value = wb.active['D6'].value  # ячейка D6 (колонка D, строка 6)
wb.close()
print(value)

#df.to_excel('clean_data.xlsx', index=False)