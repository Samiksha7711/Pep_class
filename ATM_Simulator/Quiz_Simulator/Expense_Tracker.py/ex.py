file_name = "expense.txt"
expenses = []   # list to store all expenses
name = "samiksha"


# LOAD DATA
def load_data():
    global expenses
    try:
        file = open(file_name, "r")
        lines = file.readlines()
        file.close()

        # convert each line to int/float
        for x in lines:
            expenses.append(float(x.strip()))
    except:
        pass  # if file not found, ignore


# SAVE DATA
def save_data():
    global expenses
    file = open(file_name, "w")
    for x in expenses:
        file.write(str(x) + "\n")
    file.close()


# ADD EXPENSE
def add_expense():
    global expenses
    amt = float(input("Enter amount to add: "))
    expenses.append(amt)
    save_data()
    print("Expense added successfully!")


# VIEW EXPENSES
def view_expense():
    global expenses
    if len(expenses) == 0:
        print("No expenses found!")
        return
    print("\nYour Expenses:")
    for x in expenses:
        print(x)


# TOTAL EXPENSE
def total_expense():
    global expenses
    print("Total Expense =", sum(expenses))


# MAIN PROGRAM
def main():
    global name
    load_data()
    user_name = input("Enter your name: ")

    if user_name == name:
        print("Login successful!")
    else:
        print("Wrong name! Try again.")
        return

    while True:
        print("\n------------------ Expense Menu ----------------")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Total Expense")
        print("4. EXIT")
        print("------------------------------------------------")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expense()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("Thank you for using Expense Manager!")
            break
        else:
            print("Invalid choice! Try again.")


main()
