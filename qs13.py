value = input("Enter any value: ")

try:
    if "." in value:
        value = float(value)
    else:
        value = int(value)
except ValueError:
    pass

if isinstance(value, int):
    print("You entered an integer.")
elif isinstance(value, float):
    print("You entered a float.")
elif isinstance(value, str):
    print("You entered a string.")