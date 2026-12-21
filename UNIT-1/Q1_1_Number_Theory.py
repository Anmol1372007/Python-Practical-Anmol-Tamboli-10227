
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 1
# Question: 1.1 – Menu-Driven Number Theory & Pattern Suite

def get_number():
    while True:
        try:
            return int(input("Enter a number: "))
        except ValueError:
            print("Invalid input! Enter an integer.")


while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = get_number()

        if n >= 2:
            prime = True

            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            if prime:
                print(n, "is Prime")
            else:
                print(n, "is Not Prime")
        else:
            print("Not a Prime Number")

        print("Prime Factors:")
        num = abs(n)

        if num < 2:
            print("No prime factors")
        else:
            for i in range(2, num + 1):
                while num % i == 0:
                    print(i, end=" ")
                    num = num // i
            print()

    elif choice == "2":
        n = get_number()

        # Armstrong check
        digits = str(abs(n))
        power = len(digits)
        total = 0

        for digit in digits:
            total += int(digit) ** power

        if n >= 0 and total == n:
            print(n, "is Armstrong")
        else:
            print(n, "is Not Armstrong")

        # Palindrome check
        if n >= 0 and str(n) == str(n)[::-1]:
            print(n, "is Palindrome")
        else:
            print(n, "is Not Palindrome")

    elif choice == "3":
        a = get_number()
        b = get_number()

        x = abs(a)
        y = abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        if gcd == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == "4":
        rows = get_number()

        if rows <= 0:
            print("Enter a positive number of rows.")
        else:
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()

    elif choice == "5":
        pass

    elif choice == "6":
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")
        continue
