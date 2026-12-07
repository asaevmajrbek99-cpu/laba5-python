if __name__ == "__main__":
    try:
        count = int(input("Количество пар: "))
    except ValueError:
        print("Ошибка: количество пар должно быть целым числом")
        raise SystemExit(1)

    if count < 0:
        print("Ошибка: количество пар не может быть отрицательным")
        raise SystemExit(1)

    original = {}

    # Первоначальное заполнение словаря
    for i in range(count):
        try:
            key = int(input(f"Ключ пары {i + 1}: "))
        except ValueError:
            print("Ошибка: ключ должен быть целым числом")
            continue

        value = input("Значение: ").strip()

        if not value:
            print("Ошибка: значение не должно быть пустым")
            continue
        elif key in original:
            print("Ошибка: такой ключ уже существует")
            continue
        elif value in original.values():
            print("Ошибка: такое значение уже существует")
            continue

        original[key] = value

    # Создание обратного словаря
    inverted = {}

    for key, value in original.items():
        inverted[value] = key

    # Вывод обоих словарей
    print("\nИсходный словарь:")
    print(original)

    print("Обратный словарь:")
    print(inverted)
