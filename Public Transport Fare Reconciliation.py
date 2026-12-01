passengers = []

while True:
    print("\n1. Add Passenger  2. View  3. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("Enter passenger name: ")
        fare = int(input("Enter ticket fare: "))
        paid = int(input("Enter amount paid: "))
        balance = paid - fare
        passengers.append([name, fare, paid, balance])
        print("Remaining balance:", balance)
    elif choice == 2:
        for p in passengers:
            print("Name:", p[0], "Fare:", p[1], "Paid:", p[2], "Balance:", p[3])
    elif choice == 3:
        break
    else:
        print("Invalid choice")

