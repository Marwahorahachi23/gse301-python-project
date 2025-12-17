def menu_system():
    while True:
        print("\n" + "=" * 50)
        print("STUDENT MANAGEMENT MENU")
        print("=" * 50)
        print("1. View all students")
        print("2. Add new student")
        print("3. Check eligibility for graduation")
        print("4. Find top performer")
        print("5. Exit")

        choice = input("Select an option (1-5): ")

        match choice:
            case "1":
                print("View all students selected")
            case "2":
                print("Add new student selected")
            case "3":
                print("Check eligibility for graduation selected")
            case "4":
                print("Find top performer selected")
            case "5":
                print("Exiting program...")
                break
            case _:
                print("Invalid choice. Please select a valid option.")


menu_system()
