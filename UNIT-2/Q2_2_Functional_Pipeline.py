
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 2
# Question: 2.2 Functional Data Pipeline & Recursive Toolkit

# Global variable
count = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

# Recursive List Sum
def list_sum(arr):
    if len(arr) == 0:
        return 0
    return arr[0] + list_sum(arr[1:])

# Default and keyword arguments
def greet(name="Student"):
    print("Hello", name)

# Operation counter
def operation():
    global count
    count += 1
    print("Total Operations:", count)

while True:
    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. List Sum")
    print("4. Lambda, Map and Filter")
    print("5. Default and Keyword Arguments")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter number: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()
        operation()

    elif choice == "2":
        n = int(input("Enter number: "))
        if n < 0:
            print("Negative number not allowed")
        else:
            print("Factorial:", factorial(n))
            operation()

    elif choice == "3":
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(arr))
        operation()

    elif choice == "4":
        arr = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, arr))
        even = list(filter(lambda x: x % 2 == 0, clean))
        result = list(map(lambda x: x ** 2, even))

        print("Clean Numbers:", clean)
        print("Even Numbers:", even)
        print("Squared Numbers:", result)
        operation()

    elif choice == "5":
        greet()
        greet(name="Anmol")
        operation()

    elif choice == "6":
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")
