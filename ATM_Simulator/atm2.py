file_name = "atm_data.txt"
balance = 1000
pin = "1234"

def load_data():
    global balance, pin
    try:
        file = open("atm_data.txt", "r")
        lines = file.readlines()
        file.close()
        pin = lines[0].strip()
        balance = int(lines[1].strip())
    except:
        pass

def save_data():
    file = open("atm_data.txt", "w")
    file.write(pin + "\n")
    file.write(str(balance))
    file.close()

def check_balance():
    print("Your balance is:", balance)

def deposit_money():
    global balance
    try:
        amount = int(input("Enter amount to deposit: "))
        balance = balance + amount
        save_data()
        print("Money deposited successfully")
    except:
        print("Please enter number only")

def withdraw_money():
    global balance
    try:
        amount = int(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient balance")
        else:
            balance = balance - amount
            save_data()
            print("Please collect your cash")
    except:
        print("Please enter number only")

def change_pin():
    global pin
    old_pin = input("Enter old pin: ")
    if old_pin == pin:
        new_pin = input("Enter new pin: ")
        pin = new_pin
        save_data()
        print("PIN changed successfully")
    else:
        print("Incorrect pin")

def main():
    load_data()
    user_pin = input("Enter PIN: ")
    if user_pin != pin:
        print("Incorrect PIN")
        return

    while True:
        print("\n----------- ATM MENU -----------")
        print("1. CHECK BALANCE")
        print("2. DEPOSIT MONEY")
        print("3. WITHDRAW MONEY")
        print("4. CHANGE PIN")
        print("5. EXIT")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            change_pin()
        elif choice == "5":
            print("Thank you for using ATM")
            break
        else:
            print("Invalid choice")

main()
