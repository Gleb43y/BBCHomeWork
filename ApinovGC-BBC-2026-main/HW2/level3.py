def run():
    sample = "Я изучаю Python"
    words = sample.split()
    print("\nДобро пожаловать на третий уровень!")
    print("Данный уровень реализует два метода:")
    print("1) split() — разбивает строку на список частей.")
    print("2) join() — объединяет строки из списка через заданный разделитель.")
    print("Тесты тут!")
    print("Тестовая строка:", sample)
    print("1) split():", words)
    print("Тестовый список:", words)
    print("2) join() с разделителем '-':", "-".join(words))

    number = input("\nВведите номер метода (1–2): ").strip()
    if number == "1":
        text = input("Введите строку: ")
        sep = input("Введите разделитель (Enter — разделение по пробельным символам): ")
        if sep == "":
            answer = text.split()
        else:
            answer = text.split(sep)
        print("Вывод:", answer)
    elif number == "2":
        print("Введите элементы списка через '; '.")
        print("Например: Я; изучаю; Python")
        words = input().split("; ")
        sep = input("Введите разделитель для объединения (Enter — без разделителя): ")
        print("Вывод:", sep.join(words))
    else:
        print("Такого метода нет.")
