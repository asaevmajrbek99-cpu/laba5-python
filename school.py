if __name__ == "__main__":
    try:
        count = int(input("Количество классов: "))
    except ValueError:
        print("Ошибка: количество классов должно быть целым числом")
        raise SystemExit(1)

    if count < 0:
        print("Ошибка: количество классов не может быть отрицательным")
        raise SystemExit(1)

    school = {}

    # Первоначальное заполнение словаря
    for i in range(count):
        name = input(f"Обозначение класса {i + 1}: ").strip()

        if not name:
            print("Ошибка: обозначение класса не должно быть пустым")
            continue
        elif name in school:
            print("Ошибка: такой класс уже существует")
            continue

        try:
            students = int(input("Количество учащихся: "))
        except ValueError:
            print("Ошибка: количество учащихся должно быть целым числом")
            continue

        if students < 0:
            print("Ошибка: количество учащихся не может быть отрицательным")
            continue

        school[name] = students

    # Изменение численности существующего класса
    name = input("\nКласс для изменения: ").strip()

    if name not in school:
        print("Ошибка: такой класс не найден")
    else:
        try:
            students = int(input("Новое количество учащихся: "))
        except ValueError:
            print("Ошибка: количество учащихся должно быть целым числом")
        else:
            if students < 0:
                print("Ошибка: количество учащихся не может быть отрицательным")
            else:
                school[name] = students
                print("Численность класса изменена")

    # Добавление нового класса
    name = input("\nОбозначение нового класса: ").strip()

    if not name:
        print("Ошибка: обозначение класса не должно быть пустым")
    elif name in school:
        print("Ошибка: такой класс уже существует")
    else:
        try:
            students = int(input("Количество учащихся: "))
        except ValueError:
            print("Ошибка: количество учащихся должно быть целым числом")
        else:
            if students < 0:
                print("Ошибка: количество учащихся не может быть отрицательным")
            else:
                school[name] = students
                print("Класс добавлен")

    # Удаление существующего класса
    name = input("\nКласс для удаления: ").strip()

    if name not in school:
        print("Ошибка: такой класс не найден")
    else:
        del school[name]
        print("Класс удалён")

    # Вывод итоговой информации
    print("\nСписок классов:")

    for name, students in sorted(school.items()):
        print(f"{name}: {students}")

    total = sum(school.values())
    print(f"Общее количество учащихся: {total}")