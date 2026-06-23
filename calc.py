class Calculator:
    def __init__(self):
        self.operators = "+-*/**//%"

    def exec(self, expression: str):
        data = self.input(expression)
        if data[1] == "+":
            return data[0] + data[2]
        elif data[1] == "-":
            return data[0] - data[2]
        elif data[1] == "*":
            return data[0] * data[2]
        elif data[1] == "/":
            return data[0] / data[2]
        elif data[1] == "//":
            return data[0] // data[2]
        elif data[1] == "%":
            return data[0] % data[2]
        elif data[1] == "**":
            return data[0] ** data[2]

    def input(self, expression: str):
        if not isinstance(expression, str):
            raise TypeError("Выражение должно быть строкой")
        data = expression.split()
        if len(data) != 3:
            raise ValueError("Неверное количество символов")
        if data[1] not in self.operators:
            raise ValueError("Неверный оператор")
        try:
            a = int(data[0])
            b = int(data[2])
        except ValueError:
            raise ValueError("Неверный тип значений")
        if data[1] in ["/", "//", "%"] and b == 0:
            raise ZeroDivisionError("Нельзя делить на ноль")
        return [a, data[1], b]
