class Calculator:
    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

    def multiply(self, x, y):
        return x * y

    def divide(self, x, y):
        if y == 0:
            raise ZeroDivisionError("Деление на ноль")
        return x / y

    def run(self):
        print("--- Калькулятор: Через класс ---")
        try:
            x = float(input("Введите первое число: "))
            sign = input("Введите операцию (+, -, *, /): ")
            y = float(input("Введите второе число: "))
        except ValueError:
            print("Ошибка: нужно вводить числа")
            return

        if sign == "+":
            answer = self.add(x, y)
        elif sign == "-":
            answer = self.subtract(x, y)
        elif sign == "*":
            answer = self.multiply(x, y)
        elif sign == "/":
            try:
                answer = self.divide(x, y)
            except ZeroDivisionError:
                print("Ошибка: Деление на ноль")
                return
        else:
            print("Ошибка: неизвестная операция")
            return
        print("Результат:", answer)


if __name__ == "__main__":
    calc = Calculator()
    calc.run()
