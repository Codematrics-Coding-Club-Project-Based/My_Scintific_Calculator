import math

while True:
    print("\n--- SIMPLE SCIENTIFIC CALCULATOR ---")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Square Root (√)")
    print("6. Sin")
    print("7. Cos")
    print("8. Tan")
    print("9. Log10")
    print("10. Natural Log (ln)")
    print("11. Factorial")
    print("12. Power (x^y)")
    print("13. Quadratic Equation")
    print("14. Matrix Addition")
    print("15. Exit")

    choice = int(input("Enter choice: "))

    # ---------- BASIC ----------
    if choice == 1:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", a + b)

    elif choice == 2:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", a - b)

    elif choice == 3:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", a * b)

    elif choice == 4:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        if b == 0:
            print("Cannot divide by zero")
        else:
            print("Result:", a / b)

    # ---------- SCIENTIFIC ----------
    elif choice == 5:
        x = float(input("Enter number: "))
        print("Result:", math.sqrt(x))

    elif choice == 6:
        x = float(input("Enter angle (degrees): "))
        print("Result:", math.sin(math.radians(x)))

    elif choice == 7:
        x = float(input("Enter angle (degrees): "))
        print("Result:", math.cos(math.radians(x)))

    elif choice == 8:
        x = float(input("Enter angle (degrees): "))
        print("Result:", math.tan(math.radians(x)))

    elif choice == 9:
        x = float(input("Enter number: "))
        print("Result:", math.log10(x))

    elif choice == 10:
        x = float(input("Enter number: "))
        print("Result:", math.log(x))

    elif choice == 11:
        x = int(input("Enter number: "))
        print("Result:", math.factorial(x))

    elif choice == 12:
        a = float(input("Enter base: "))
        b = float(input("Enter power: "))
        print("Result:", a ** b)

    # ---------- QUADRATIC ----------
    elif choice == 13:
        print("Solve ax^2 + bx + c = 0")
        a = float(input("Enter a: "))
        b = float(input("Enter b: "))
        c = float(input("Enter c: "))

        d = b**2 - 4*a*c

        if d > 0:
            r1 = (-b + math.sqrt(d)) / (2*a)
            r2 = (-b - math.sqrt(d)) / (2*a)
            print("Roots are real:", r1, "and", r2)

        elif d == 0:
            r = -b / (2*a)
            print("Roots are equal:", r)

        else:
            real = -b / (2*a)
            imag = math.sqrt(-d) / (2*a)
            print("Complex roots:", real, "+", imag, "i and", real, "-", imag, "i")

    # ---------- MATRIX ADDITION ----------
    elif choice == 14:
        print("Matrix Addition (2x2)")

        print("Enter first matrix:")
        a11 = int(input("a11: "))
        a12 = int(input("a12: "))
        a21 = int(input("a21: "))
        a22 = int(input("a22: "))

        print("Enter second matrix:")
        b11 = int(input("b11: "))
        b12 = int(input("b12: "))
        b21 = int(input("b21: "))
        b22 = int(input("b22: "))

        print("Result Matrix:")
        print(a11 + b11, a12 + b12)
        print(a21 + b21, a22 + b22)

    # ---------- EXIT ----------
    elif choice == 15:
        print("Goodbye !!")
        break

    else:
        print("Invalid choice!")
