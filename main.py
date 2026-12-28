
students = ["Mehran", "Ali", "Maryam"]

while True:

    print("\n____STUDENT MANAGEMENT SYSTEM____")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    try:
        user = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if user == 1:
        name = input("Enter student name: ").strip()

        if name == "":
            print("Name cannot be empty!")

        elif any(name.lower() == s.lower() for s in students):
            print("Student already exists!")

        else:
            students.append(name)
            print("Student added successfully!")

    elif user == 2:
        if students:
            print("\nStudent List:")

            for number, student in enumerate(students, start=1):
                print(number, student)

            print("Total students:", len(students))

        else:
            print("No students available!")

    elif user == 3:
        search_name = input("Enter student name to search: ").strip()

        found = False

        for number, student in enumerate(students, start=1):
            if search_name.lower() == student.lower():
                print("Student found!")
                print("Number:", number)
                print("Name:", student)
                found = True
                break

        if not found:
            print("Student not found!")

    elif user == 4:
        old_name = input("Enter old student name: ").strip()

        position = None

        for i, student in enumerate(students):
            if old_name.lower() == student.lower():
                position = i
                break

        if position is not None:
            new_name = input("Enter new student name: ").strip()

            if new_name == "":
                print("New name cannot be empty!")

            elif any(
                new_name.lower() == s.lower()
                for i, s in enumerate(students)
                if i != position
            ):
                print("This student name already exists!")

            else:
                students[position] = new_name
                print("Student updated successfully!")

        else:
            print("Student not found!")

    elif user == 5:
        delete_name = input("Enter student name to delete: ").strip()

        position = None

        for i, student in enumerate(students):
            if delete_name.lower() == student.lower():
                position = i
                break

        if position is not None:
            students.pop(position)
            print("Student deleted successfully!")

        else:
            print("Student not found!")

    elif user == 6:
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
