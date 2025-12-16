balance = 1000
pin = 1234

while True:
    print("\n===== MAIN MENU =====")
    print("1. Check PIN")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    option = int(input("Enter option number: "))

    # Option 1: Check PIN
    if option == 1:
        checkPin = int(input("Enter your PIN: "))

        if checkPin != pin:
            print("Incorrect PIN. Access denied.")
        else:
            print("PIN accepted. You can proceed.")

    # Option 2: Deposit
    elif option == 2:
        checkPin = int(input("Enter your PIN: "))

        if checkPin != pin:
            print("Deposit failed. Incorrect PIN.")
        else:
            deposit = int(input("Enter amount to deposit: "))

            if deposit > 0:
                balance += deposit
                print("Deposit successful.")
                print("Balance after deposit:", balance)
            else:
                print("Invalid deposit amount.")

    # Option 3: Withdraw
    elif option == 3:
        checkPin = int(input("Enter your PIN: "))

        if checkPin != pin:
            print("Withdrawal failed. Incorrect PIN.")
        else:
            withdraw = int(input("Enter amount to withdraw: "))

            if withdraw > 0 and withdraw <= balance:
                balance -= withdraw
                print("Withdrawal successful.")
                print("Balance after withdrawal:", balance)
            else:
                print("Insufficient funds or invalid amount.")

    # Option 4: Exit
    elif option == 4:
        print("Thank you for using the ATM. Goodbye.")
        break

    # Invalid option
    else:
        print("Invalid option. Please try again.")
