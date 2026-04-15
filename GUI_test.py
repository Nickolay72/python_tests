# Ваша функция
import os
from typing import Optional

# 1. Определяем нашу функцию с аннотациями типов
def create_file(
    path: str,
    filename: str,
    content: str,
    overwrite: bool = False
) -> Optional[bool]:
    """
    Простая функция для создания файла.
    """
    full_path = os.path.join(path, filename)
    if not os.path.exists(full_path) or overwrite:
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return Falsepter.run()             # Запускаем окно с интерфейсом!

from pyguiadapter.adapter import GUIAdapter

# 2. Создаем адаптер
adapter = GUIAdapter()

# 3. Добавляем нашу функцию в адаптер
adapter.add(create_file)

# 4. Запускаем GUI-приложение
adapter.run()