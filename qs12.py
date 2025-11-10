correct_password = "pass123"

max_tries = 3
tries = 0

while tries < max_tries:
    password_input= input("Enter password: ")
    if password_input == correct_password:
        print("Access granted ")
        break
    tries += 1
    if tries < max_tries:
        print(f"Wrong password. You have {max_tries - tries} attempt(s) left.\n")
else:
    print("Account blocked due to too many failed attempts.")