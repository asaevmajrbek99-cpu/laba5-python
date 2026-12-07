if  __name__=="__main__":
    text = input("Введите строку: ").lower()

    vowels = {"а", "е", "ё", "и", "о", "у", "ы", "э", "ю", "я"}

    count = 0
    found_vowels = set()

    for char in text:
        if char in vowels:
            count += 1
            found_vowels.add(char)

    print(f"Количество гласных: {count}")
    print(f"Попавшиеся гласные буквы: {sorted(found_vowels)}")            