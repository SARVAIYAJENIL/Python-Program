balance = 1000.00  # Initial starting balance

while True:
    print("\n--- BANK ACCOUNT MENU ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        print(f"Current Balance: Rs. {balance:.2f}")

    elif choice == "2":
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print(f"Deposited Rs. {amount:.2f}. New Balance: Rs. {balance:.2f}")
        else:
            print("Invalid amount. Deposit must be greater than zero.")

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount. Withdrawal must be greater than zero.")
        elif amount > balance:
            print("Insufficient funds! Withdrawal denied.")
        else:
            balance -= amount
            print(f"Withdrew Rs. {amount:.2f}. Remaining Balance: Rs. {balance:.2f}")

    elif choice == "4":
        print("Thank you for banking with us. Goodbye!")
        break

    else:
        print("Invalid choice. Please select an option from 1 to 4.")
