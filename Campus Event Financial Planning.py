expenses = []
budget = int(input("Enter event budget: "))

while True:
    print("\n1. Add Expense  2. View Expenses  3. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        item = input("Enter expense name: ")
        amount = int(input("Enter amount: "))
        expenses.append([item, amount])
        print("Expense added!")
    elif choice == 2:
        total = 0
        for e in expenses:
            print(e[0], ":", e[1])
            total += e[1]
        print("Total Expense:", total)
        print("Remaining Budget:", budget - total)
    elif choice == 3:
        break
