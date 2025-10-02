import os

FILE = "expense.txt"

def add_expense():

    date = input("Enter date : ")
    category = input("Enter category : ")
    amount = input("Enter amount: ")


    with open(FILE, "a") as file:
        file.write(f"{date},{category},{amount},\n")

    print(" Expense added successfully!\n")


def view_expenses():


    with open(FILE, "r") as file:
        lines = file.readlines()

    if len(lines) <= 1:
        print("No expenses recorded yet.\n")
        return

    print("\n Your Expenses:")
    print("-" * 50)
    for line in lines[1:]:  # skip header
        date, category, amount= line.strip().split(",", 3)
        print(f"Date: {date} | Category: {category} | Amount: {amount} ")
    print("-" * 50 + "\n")


def total_expenses():

    total = 0
    with open(FILE, "r") as file:
        lines = file.readlines()[1:]  # skip header
        for line in lines:
            parts = line.strip().split(",", 3)
            if len(parts) >= 3:
                try:
                    total += int(parts[2])
                except ValueError:
                    pass

    print(f""
          f" Total Expenses: {total}\n")


def main():
    while True:
        print(" Expense Tracker ")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expenses")


        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
            break
        else:
            print("Invalid choice! Please try again.\n")


if __name__ == "__main__":
    # If file doesn't exist, create it with header
    if not os.path.exists(FILE):
        with open(FILE, "w") as file:
            file.write("Date,Category,Amount\n")
    main()
