def run_calculator():
    print("--- Калькулятор: 1 функция и while ---")
    print("Для выхода введите 'q' вместо числа.")
    while True:
        first = input("\nВведите первое число (или 'q'): ")
        if first.lower() == "q":
            break
        try:
            x = float(first)
            sign = input("Введите операцию (+, -, *, /): ")
            y = float(input("Введите второе число: "))
        except ValueError:
            print("Ошибка: нужно вводить числа")
            continue

        if sign == "+":
            answer = x + y
        elif sign == "-":
            answer = x - y
        elif sign == "*":
            answer = x * y
        elif sign == "/" and y == 0:
            print("Ошибка: деление на ноль")
            continue
        elif sign == "/":
            answer = x / y
        else:
            print("Ошибка: неизвестная операция")
            continue
        print("Результат:", answer)


run_calculator()
