from models import Calculator

# Създаване на обект
calc = Calculator()

while True:

    print("\n===== КАЛКУЛАТОР =====")
    print("1. Събиране")
    print("2. Изваждане")
    print("3. Умножение")
    print("4. Деление")
    print("5. История")
    print("6. Изход")

    choice = input("Изберете операция: ")

    # Изход
    if choice == "6":
        print("Програмата приключи.")
        break

    # История
    elif choice == "5":
        calc.show_history()

    # Операции
    elif choice in ["1", "2", "3", "4"]:

        try:
            a = float(input("Въведете първо число: "))
            b = float(input("Въведете второ число: "))

            if choice == "1":
                print("Резултат:", calc.add(a, b))

            elif choice == "2":
                print("Резултат:", calc.subtract(a, b))

            elif choice == "3":
                print("Резултат:", calc.multiply(a, b))

            elif choice == "4":
                print("Резултат:", calc.divide(a, b))

        except ValueError:
            print("Моля въведете валидно число!")

    # Невалиден избор
    else:
        print("Невалидна опция!")