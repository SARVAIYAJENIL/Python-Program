# 21.write a program to check the atm pin and withdrawal amount.(nested if)

Amount = 50000
atm_pin = 123456789

check_atm_pin = int(input("Enter your ATM pin: "))
Enter_amount = int(input("Enter your withdrawl amount: "))

if check_atm_pin == atm_pin:
    print("Your pin: ", check_atm_pin)
    if Amount < Enter_amount:
        print("Insufficient Balance!")
    else:
        print("Your Withdrawl amount:", Enter_amount)
else:
    print("Incorrect Pin!")
