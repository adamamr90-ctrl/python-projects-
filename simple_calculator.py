# Simple Python Calculator
# Supports basic arithmetic + advanced operations

import math


# ---------------- BASIC OPERATIONS ---------------- #

def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b


def modulus(a, b):
    return a % b


def exponentiation(a, b):
    return a ** b


def floor_division(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a // b


def square_root(a):
    if a < 0:
        return "Error: Cannot calculate square root of negative number"
    return math.sqrt(a)


# ---------------- CALCULATOR LOGIC ---------------- #

def calculator():
    """
    Main function that runs the calculator program
    """

    while True:
        print("\n--- Simple Calculator ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Exponentiation")
        print("7. Floor Division")
        print("8. Square Root")
        print("9. Exit")

        try:
            operation = int(input("\nEnter operation (1-9): "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        # Exit option
        if operation == 9:
            print("Thank you for using the calculator!")
            break

        # ---------------- INPUT HANDLING ---------------- #

        try:
            if operation == 8:
                a = float(input("Enter number: "))
            else:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
        except ValueError:
            print("Invalid number input.")
            continue

        # ---------------- OPERATIONS ---------------- #

        if operation == 1:
            print("Result:", addition(a, b))

        elif operation == 2:
            print("Result:", subtraction(a, b))

        elif operation == 3:
            print("Result:", multiplication(a, b))

        elif operation == 4:
            print("Result:", division(a, b))

        elif operation == 5:
            print("Result:", modulus(a, b))

        elif operation == 6:
            print("Result:", exponentiation(a, b))

        elif operation == 7:
            print("Result:", floor_division(a, b))

        elif operation == 8:
            print("Result:", square_root(a))

        else:
            print("Invalid operation. Choose between 1 and 9.")


# Run program
calculator()
