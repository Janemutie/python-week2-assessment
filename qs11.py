user_profile = {
    "name" : "Jane Doe" ,
    "email" : "jane@example.com" ,
    "verified" : False
}
print("Has the user verified their account? (yes/no): ")
response = input("Yes or No: ")

if response == "yes":
    response = response.lower()
    user_profile["verified"] = True
    print("Updated dictionary.")
else:
    print("Verification pending.")