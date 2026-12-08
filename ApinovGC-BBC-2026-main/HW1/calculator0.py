print("--- Калькулятор: Последовательный ---")
try:
    x = float(input("Введите первое число: "))
    sign = input("Введите операцию (+, -, *, /): ")
    y = float(input("Введите второе число: "))

    if sign == "+":
        print("Результат:", x + y)
    elif sign == "-":
        print("Результат:", x - y)
    elif sign == "*":
        print("Результат:", x * y)
    elif sign == "/" and y == 0:
        print("Ошибка: деление на ноль")
    elif sign == "/":
        print("Результат:", x / y)
    else:
        print("Ошибка: неизвестная операция")
except ValueError:
    print("Ошибка: нужно вводить числа")
