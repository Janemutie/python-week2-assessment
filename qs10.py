car_name = ["jeep", "suv", "sedan"]

input = input("Enter a car name: ")
input = input.lower()
if input in car_name:
    print("We have the car type!")
else:
    print("Sorry,not available!")