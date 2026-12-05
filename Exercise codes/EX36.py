# 36.give the user 3 chances to enter the correct password.(for/while).

correct_password = "admin123"

for attempt in range(1, 4):
    password = input(f"Attempt {attempt}/3 - Enter password: ")

    if password == correct_password:
        print("Access granted!")
        break
    else:
        print("Incorrect password.")
else:
    print("Account locked. Too many failed attempts.")
