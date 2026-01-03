# TODO импортировать необходимые молули


import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    """
    Конвертирует CSV файл в JSON формат.
    Читает CSV файл, преобразует каждую строку в словарь и записывает в JSON файл.
    """
    data = []

    # Чтение CSV файла
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csv_file:
        # Используем DictReader для автоматического создания словарей с заголовками в качестве ключей
        csv_reader = csv.DictReader(csv_file, delimiter=',')

        # Преобразуем каждую строку в словарь и добавляем в список
        for row in csv_reader:
            # OrderedDict автоматически преобразуется в обычный dict при сериализации
            data.append(row)

    # Запись в JSON файл с отступами
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as json_file:
        # Используем indent=4 для красивого форматирования
        json.dump(data, json_file, indent=4, ensure_ascii=False)


if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME, encoding='utf-8') as output_f:
        for line in output_f:
            print(line, end="")