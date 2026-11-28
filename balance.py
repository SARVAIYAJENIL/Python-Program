balance = 20000

amount = int(input("Enter the amout for withdraw: "))

if amount <= balance:
    final_amount = balance - amount
    print("fianl output: ", final_amount)
else:
    print("Amount Successful Withdrawal")
