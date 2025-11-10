random_integers = [15,26,4,82,9,56,18]
greater_than_10 = []

for number in random_integers:
    if number > 10:
       added = greater_than_10.append(number)
    else:
        print(f"{number} is not greater than 10")
    continue

print(f"The numbers greater than 10 are: {greater_than_10}")
print("The total numbers greater than 10 is: ", sum(greater_than_10))