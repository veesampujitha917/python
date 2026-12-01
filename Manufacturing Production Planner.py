products = []
target = int(input("Enter production target: "))

while True:
    print("\n1. Add Product  2. View Production  3. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        products.append([name, quantity])
        print("Product added!")
    elif choice == 2:
        total = 0
        for p in products:
            print(p[0], ":", p[1])
            total += p[1]
        print("Total Production:", total)
        print("Remaining Target:", target - total)
    elif choice == 3:
        break
