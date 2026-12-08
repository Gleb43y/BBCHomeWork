def run():
    digits = "12345"
    letters = "Привет"
    spaces = "   Привет мир   "
    example = "Привет, {}! Тебе {} лет."
    print("\nДобро пожаловать на четвёртый уровень!")
    print("Данный уровень реализует четыре метода:")
    print("1) isdigit() — проверяет, состоит ли непустая строка из цифр.")
    print("2) isalpha() — проверяет, состоит ли непустая строка из букв.")
    print("3) strip() — удаляет символы с начала и конца строки.")
    print("   Без аргумента удаляет пробельные символы.")
    print("4) format() — подставляет значения в шаблон строки.")
    print("Тесты тут!")
    print("1) " + repr(digits) + ".isdigit():", digits.isdigit())
    print("2) " + repr(letters) + ".isalpha():", letters.isalpha())
    print("3) " + repr(spaces) + ".strip():", repr(spaces.strip()))
    print("4) format():", example.format("Анна", 20))

    number = input("\nВведите номер метода (1–4): ").strip()
    if number == "1":
        text = input("Введите строку: ")
        print("Вывод:", text.isdigit())
    elif number == "2":
        text = input("Введите строку: ")
        print("Вывод:", text.isalpha())
    elif number == "3":
        text = input("Введите строку: ")
        chars = input("Введите символы для удаления с краёв (Enter — пробельные символы): ")
        if chars == "":
            answer = text.strip()
        else:
            answer = text.strip(chars)
        print("Вывод:", repr(answer))
    elif number == "4":
        print("Введите шаблон с {} или числовыми полями {0}, {1} и т. д.")
        print("Например:", example)
        pattern = input("Шаблон: ")
        print("Введите значения через '; '.")
        print("Например: Анна; 20")
        values = input().split("; ")
        try:
            answer = pattern.format(*values)
            print("Вывод:", answer)
        except (IndexError, KeyError, ValueError) as error:
            print("Ошибка форматирования:", error)
            print("Проверьте шаблон и количество введённых значений.")
    else:
        print("Такого метода нет.")
