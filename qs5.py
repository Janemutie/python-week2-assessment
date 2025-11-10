product = input("Enter the product name: ")
price = float(input("Enter the product price: "))

if price > 10000:
    discount = 0.2 
elif price >= 5000 and price <= 10000:
    discount = 0.1
else:
    discount = 0

discounted_price = price * discount
print(f"The {product} now costs {discounted_price} after discount.")