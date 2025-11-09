# Discount Program
product_name = input("Enter product name")
product_price = float(input("Enter product price"))

if product_price > 10000:
    discount = 0.20
elif product_price >= 5000 and product_price <= 10000:
    discount = 0.10
else:
    discount = 0.00

discounted_price = product_price - (product_price*discount)
print(f"The {product_name} now costs {discounted_price: .2f} after discount")
