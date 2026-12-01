name = input("Enter customer name: ")
productid = int(input("Enter product name:"))
days = int(input("Enter number of days since delivery: "))
if days <= 7 and days >= 0:
    print("Product is eligible for return")
else:
    print("Product is not eligible for return")
    
print("\n----- Product Details -----")
print("Customer Name:", name)
print("product id:",product)
print("Days since delivery:",days)
print("thankyou for shopping")
