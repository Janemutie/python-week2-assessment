colors = ["red", "green", "yellow"]
fruits = ["apple", "banana", "apple"]

count = 0
for x in colors:
    for y in fruits:
        count += 1

        print(f"{x} : {y}")

print(f"Total combinations: {count}")