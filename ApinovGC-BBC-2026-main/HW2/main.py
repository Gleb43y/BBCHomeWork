import level1
import level2
import level3
import level4
import level5


def main():
    print("Здравствуйте! Добро пожаловать в программу работы со строками!")
    try:
        number = int(input("Выберите уровень (1–5): "))
    except ValueError:
        print("Ошибка: номер уровня должен быть целым числом.")
        return

    if number == 1:
        level1.run()
    elif number == 2:
        level2.run()
    elif number == 3:
        level3.run()
    elif number == 4:
        level4.run()
    elif number == 5:
        level5.run()
    else:
        print("Такого уровня нет. Выберите число от 1 до 5.")


if __name__ == "__main__":
    main()
