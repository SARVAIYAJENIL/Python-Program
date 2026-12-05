# 37.display a food menu,accept multiple orders and calcuulate the final bill.(nested loop)

menu = {
    1: ("Burger", 120),
    2: ("Pizza", 250),
    3: ("Pasta", 180),
    4: ("French Fries", 90),
    5: ("Cold Coffee", 80),
}

# Outer loop: handles multiple customer orders
while True:
    print("\n--- FOOD MENU ---")
    for code, (item, price) in menu.items():
        print(f"{code}. {item:<15} - Rs. {price}")
    print("0. Finish Current Order")

    total_bill = 0

    # Inner loop: accepts multiple items for the current order
    while True:
        choice = int(input("\nEnter item number (0 to finish): "))

        if choice == 0:
            break
        elif choice in menu:
            qty = int(input(f"Enter quantity for {menu[choice][0]}: "))
            if qty > 0:
                cost = menu[choice][1] * qty
                total_bill += cost
                print(f"Added {qty} x {menu[choice][0]} = Rs. {cost}")
            else:
                print("Quantity must be at least 1.")
        else:
            print("Invalid item number. Please try again.")

    print(f"\nFinal Bill for this order: Rs. {total_bill:.2f}")

    next_order = (
        input("\nDo you want to take another order? (yes/no): ").strip().lower()
    )
    if next_order != "yes":
        print("Thank you! System closed.")
        break
