def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    if y == 0:
        return "Ошибка: деление на ноль"
    return x / y


def main():
    print("--- Калькулятор: Через функции ---")
    try:
        x = float(input("Введите первое число: "))
        sign = input("Введите операцию (+, -, *, /): ")
        y = float(input("Введите второе число: "))
    except ValueError:
        print("Ошибка: нужно вводить числа")
        return

    if sign == "+":
        answer = add(x, y)
    elif sign == "-":
        answer = subtract(x, y)
    elif sign == "*":
        answer = multiply(x, y)
    elif sign == "/":
        answer = divide(x, y)
    else:
        print("Ошибка: неизвестная операция")
        return
    print("Результат:", answer)


if __name__ == "__main__":
    main()
