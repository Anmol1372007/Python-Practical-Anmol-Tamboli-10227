
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 2
# Question: 2.3 Fault-Tolerant Scientific Calculator

import math

history = []

class NegativeSqrtError(Exception):
    pass

while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Show History")
    print("10. Exit")

    choice = input("Enter choice: ")

    if choice == "10":
        print("Calculator Closed!")
        break

    try:
        if choice == "9":
            print("Calculation History:", history)
            continue

        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b
            elif choice == "2":
                result = a - b
            elif choice == "3":
                result = a * b
            elif choice == "4":
                result = a / b
            else:
                result = a ** b

        elif choice in ["6", "7", "8"]:
            a = float(input("Enter number: "))

            if choice == "6":
                if a < 0:
                    raise NegativeSqrtError("Negative square root!")
                result = math.sqrt(a)

            elif choice == "7":
                result = math.log(a)

            else:
                result = math.sin(math.radians(a))

        else:
            print("Invalid Choice!")
            continue

        if not math.isfinite(result):
            raise OverflowError("Result is too large!")

    except ValueError:
        print("Invalid input! Enter a number.")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    except OverflowError as e:
        print(e)

    except NegativeSqrtError as e:
        print(e)

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Calculation Attempt Completed!")
