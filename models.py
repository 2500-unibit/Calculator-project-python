class Calculator:

    # Конструктор
    def __init__(self):
        self.history = []

    # Събиране
    def add(self, a, b):

        result = a + b
        self.history.append(f"{a} + {b} = {result}")

        return result

    # Изваждане
    def subtract(self, a, b):

        result = a - b
        self.history.append(f"{a} - {b} = {result}")

        return result

    # Умножение
    def multiply(self, a, b):

        result = a * b
        self.history.append(f"{a} * {b} = {result}")

        return result

    # Деление
    def divide(self, a, b):

        if b == 0:
            return "Грешка! Деление на 0."

        result = a / b
        self.history.append(f"{a} / {b} = {result}")

        return result

    # Показване на история
    def show_history(self):

        if not self.history:
            print("Няма извършени операции.")
            return

        print("\n===== ИСТОРИЯ =====")

        for operation in self.history:
            print(operation)