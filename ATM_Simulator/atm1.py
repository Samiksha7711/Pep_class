#ATM SIMULATOR
file_name="atm_data.txt"
#balance is a global variable that stores money
balance = 1000
#pin is a global variable that stores ATM pin
pin ="1234"


#LOAD DATA
def load_data():
    #global keyword allows us to modify outside variables
    global balance,pin
    try:
        file = open("atm_data.txt", "r")
        lines = file.readlines()  # spelling fixed
        file.close()
        pin = lines[0].strip()
        balance = int(lines[1].strip())
    except:
        #if file does not exists or error occurs
        #pass means "Do nothing"
        #program will use default balance and pin
        pass


#CHECK BALANCE
def check_balance():
    print("your balance is:", balance)


#SAVE DATA
def save_data():
    #open the file
    file = open("atm_data.txt", "w")
    #write a pin into the file and go to next line
    file.write(pin + "\n")
    #write balance as string
    file.write(str(balance))
    #close the file
    file.close()


#DEPOSIT MONEY
def deposit_money():
    # global allows changing original balance
    global balance
    try:
        amount = int(input("enter amount to deposit:"))
        balance = balance + amount
        #save the updated balance to the file
        save_data()
        print("money is deposited sucessfully")
    except:
        print("please enter number only")


#WITHDRAW MONEY
def withdraw_money():
    global balance
    try:
        amount = int(input("enter amount to be withdraw:"))
        if amount > balance:
            print("Isufficient balance")
        else:
            balance = balance - amount
            save_data()
            print("please collect your cash !!!!!!")
    except:
        print("please enter number only")


#CHANGE PIN
def change_pin():
    global pin
    #ask user for old pin
    old_pin = input("enter the old pin:")
    #check if the old pin matches
    if old_pin == pin:
        #ask for new pin
        new_pin = input("enter your new pin:")
        pin = new_pin
        save_data()
        print("pin changed suscessfully")
    else:
        print("incorrect pin")


#MAIN PROGRAM
def main():
    #load data when program starts
    load_data()
    #ask user to enter the pin
    user_pin = input("enter the pin:")
    #if pin is wrong stop the program
    if user_pin != pin:
        print("incorrect pin")
        return

    #starts infinte loop
    while True:
        print("\n--------------------ATM MENU-------")
        print("1. CHECK BALANCE")
        print("2. DEPOSIT MONEY")
        print("3. WITHDRAW MONEY")
        print("4. CHANGE PIN")
        print("5. EXIT")

        choice = input("enter your choice:")
        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()     # corrected
        elif choice == "4":
            change_pin()
        elif choice == "5":
            print("thank you for using ATM")
            break
        else:
            print('Invalid choice')


# run program
main()
