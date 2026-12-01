name = input("Enter customer name: ")
product = input("Enter product name:")
days = int(input("Enter number of days since delivery: "))
if days <= 7 and days >= 0:
    print("Product is eligible for return")
else:
    print("Product is not eligible for return")
    
print("\n----- Product Details -----")
print("Customer Name:", name)
print("product name:",product)
print("Days since delivery:",days)
print("thankyou for shopping")
