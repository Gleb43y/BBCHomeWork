def run():
    sample = "пРиВет МИР"
    print("\nДобро пожаловать на первый уровень!")
    print("Данный уровень реализует три метода:")
    print("1) upper() — переводит строку в верхний регистр.")
    print("2) lower() — переводит строку в нижний регистр.")
    print("3) capitalize() — делает первую букву заглавной, остальные строчными.")
    print("Тесты тут!")
    print("Тестовая строка:", sample)
    print("1)", sample.upper())
    print("2)", sample.lower())
    print("3)", sample.capitalize())

    print("\nВведите строку и номер метода через ', '.")
    print("Например: Привет мир, 1")
    parts = input().rsplit(", ", 1)
    if len(parts) != 2:
        print("Ошибка: нужно ввести строку и номер метода через ', '.")
        return

    text = parts[0]
    number = parts[1]
    if number == "1":
        print("Вывод:", text.upper())
    elif number == "2":
        print("Вывод:", text.lower())
    elif number == "3":
        print("Вывод:", text.capitalize())
    else:
        print("Такого метода нет.")
