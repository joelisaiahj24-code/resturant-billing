print("1. Pizza - 200")
print("2. Burger - 100")
print("3. Sandwich - 80")

name = input("Enter customer name: ")
choice = int(input("Select food item: "))
qty = int(input("Enter quantity: "))

if choice == 1:
    price = 200
    item = "Pizza"
elif choice == 2:
    price = 100
    item = "Burger"
elif choice == 3:
    price = 80
    item = "Sandwich"
else:
    price = 0
    item = "Invalid"

total = price * qty
discount = total * 0.05
final = total - discount

print("Customer:", name)
print("Item:", item)
print("Quantity:", qty)
print("Final bill:", final)