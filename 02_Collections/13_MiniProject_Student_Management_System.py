# Student Management System

students = ["Alice", "Bob", "Charlie"]

while True:
    print("\n----- Student Management System -----")
    print("1. Display student list")
    print("2. Access a student by index")
    print("3. Add a student")
    print("4. Remove a student")
    print("5. Update a student name")
    print("6. Show list slicing")
    print("7. Show list length")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nStudent List:")
        for i, student in enumerate(students):
            print(f"{i}: {student}")

    elif choice == "2":
        index = int(input("Enter index: "))
        if 0 <= index < len(students):
            print("Student:", students[index])
        else:
            print("Invalid index!")

    elif choice == "3":
        name = input("Enter student name to add: ")
        students.append(name)
        print("Student added successfully.")

    elif choice == "4":
        name = input("Enter student name to remove: ")
        if name in students:
            students.remove(name)
            print("Student removed successfully.")
        else:
            print("Student not found!")

    elif choice == "5":
        index = int(input("Enter index to update: "))
        if 0 <= index < len(students):
            new_name = input("Enter new name: ")
            students[index] = new_name
            print("Student updated successfully.")
        else:
            print("Invalid index!")

    elif choice == "6":
        print("\nList Slicing Examples:")
        print("First two students:", students[:2])     # omitted end
        print("From index 1 onward:", students[1:])   # omitted start
        print("Middle slice:", students[1:3])

    elif choice == "7":
        print("Total number of students:", len(students))

    elif choice == "8":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")