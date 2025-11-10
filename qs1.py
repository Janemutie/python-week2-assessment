age  = input("Enter your age! ")
if int(age) > 18:
    print("Access granted - you receive a complimentary gift!")
elif int(age) >= 16 and int(age) <= 18:
    print("Access granted - enjoy a juice pack!")
else:
    print("Access denied - you are too young!")