students = []

while True:
    print("\n1. Add Student  2. View Students  3. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        marks = int(input("Enter marks: "))
        students.append([name, roll, marks])
        print("Student added successfully!")
    elif choice == 2:
        for s in students:
            print("Name:", s[0], "Roll:", s[1], "Marks:", s[2])
    elif choice == 3:
        break
