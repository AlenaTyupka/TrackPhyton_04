# TODO решите задачу
def task() -> float:
    import json

    def task() -> float:
        """
        Читает JSON файл, вычисляет сумму произведений score * weight для каждого словаря.
        Возвращает результат, округленный до 3 знаков после запятой.
        """
        # Открываем и читаем файл input.json
        with open('input.json', 'r', encoding='utf-8') as file:
            data = json.load(file)

        total_sum = 0.0

        # Проходим по всем словарям в списке
        for item in data:
            # Получаем значения score и weight из текущего словаря
            score = item.get("score", 0)
            weight = item.get("weight", 0)

            # Вычисляем произведение и добавляем к общей сумме
            total_sum += score * weight

        # Округляем результат до 3 знаков после запятой
        return round(total_sum, 3)

    if __name__ == "__main__":
        result = task()
        print(result)

print(task())
