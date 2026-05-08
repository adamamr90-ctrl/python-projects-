# Expense Tracker - Simple CLI Project
# This program allows users to add expenses and view basic statistics

# List to store all expenses in memory
expenses = []

# Create or overwrite the file and add header
user_name = input("What's your name? ").capitalize().strip()

with open("expenses_data.txt", "w") as file:
    file.write(f"{user_name}'s Expense Tracker\n")

print(f"\nHello {user_name}, welcome to the Expense Tracker!\n")


# ---------------- FUNCTIONS ---------------- #

def add_expense(expense):
    """
    Adds an expense to the list and saves it to a file.
    expense = [name, amount]
    """
    with open("expenses_data.txt", "a") as file:
        file.write(f"- {expense[0]} => {expense[1]}\n")
    
    expenses.append(expense)


def total_amount(expenses):
    """Returns total amount of all expenses"""
    if not expenses:
        return "No expenses recorded."

    total = 0
    for item in expenses:
        total += item[1]
    return total


def most_expensive(expenses):
    """Returns the highest expense"""
    if not expenses:
        return "No expenses recorded."

    max_name = ""
    max_amount = 0

    for item in expenses:
        if item[1] > max_amount:
            max_amount = item[1]
            max_name = item[0]

    return f"Most expensive: {max_name} ({max_amount})"


def lowest_expense(expenses):
    """Returns the lowest expense"""
    if not expenses:
        return "No expenses recorded."

    min_name = expenses[0][0]
    min_amount = expenses[0][1]

    for item in expenses:
        if item[1] < min_amount:
            min_amount = item[1]
            min_name = item[0]

    return f"Lowest expense: {min_name} ({min_amount})"


def average_expense(expenses):
    """Returns average expense amount"""
    if not expenses:
        return "No expenses recorded."

    total = 0
    for item in expenses:
        total += item[1]

    avg = total / len(expenses)
    return f"Average expense: {round(avg, 2)}"


# ---------------- MAIN PROGRAM LOOP ---------------- #

while True:
    print("\nChoose an option:")
    print("1. Add Expense")
    print("2. Show All Expenses (File)")
    print("3. Total Amount")
    print("4. Maximum Expense")
    print("5. Minimum Expense")
    print("6. Average Expense")
    print("7. Exit")

    # Input validation
    while True:
        try:
            choice = int(input("\nEnter choice (1-7): "))
            if 1 <= choice <= 7:
                break
            else:
                print("Please enter a number between 1 and 7.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    # ---------------- OPTIONS ---------------- #

    if choice == 1:
        # Add new expense
        try:
            name = input("Enter expense name: ").capitalize().strip()
            amount = float(input("Enter expense amount: "))
            add_expense([name, amount])
            print("Expense added successfully!")
        except ValueError:
            print("Invalid amount. Please enter a number.")

    elif choice == 2:
        # Show file content
        with open("expenses_data.txt", "r") as file:
            print("\n" + file.read())

    elif choice == 3:
        print(total_amount(expenses))

    elif choice == 4:
        print(most_expensive(expenses))

    elif choice == 5:
        print(lowest_expense(expenses))

    elif choice == 6:
        print(average_expense(expenses))

    else:
        print(f"\nGoodbye {user_name}! Thanks for using Expense Tracker.")
        break
