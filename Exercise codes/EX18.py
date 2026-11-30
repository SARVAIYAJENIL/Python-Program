print("====== RESTAURANT MENU ======")
print("1. Pizza        - ₹250")
print("2. Burger       - ₹120")
print("3. Pasta        - ₹180")
print("4. Sandwich     - ₹100")
print("5. Cold Coffee  - ₹90")
print("=============================")

choice = int(input("Enter your choice (1-5): "))
qty = int(input("Enter quantity: "))

if choice == 1:
    item = "Pizza"
    price = 250
elif choice == 2:
    item = "Burger"
    price = 120
elif choice == 3:
    item = "Pasta"
    price = 180
elif choice == 4:
    item = "Sandwich"
    price = 100
elif choice == 5:
    item = "Cold Coffee"
    price = 90
else:
    item = None
    price = 0
    print("Invalid choice! Please select a number between 1 and 5.")

if item is not None:
    total = price * qty
    print(f"\nYou ordered: {qty} x {item}")
    print(f"Total Bill: ₹{total}")
