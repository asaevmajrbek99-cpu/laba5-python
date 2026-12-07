if __name__ == "__main__":
    first = input("Введите первую строку: ")

    second = input("Введите вторую строку: ")

    common = set(first) & set(second)

    print(f"Общие символы: {sorted(common)}")