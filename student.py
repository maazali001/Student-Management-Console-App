def display_menu():
    print("\nStudent Record System")
    print("1. Add a new student")
    print("2. View all students")
    print("3. Search a student by name")
    print("4. Update marks of a student")
    print("5. Exit")

def add_student(students):
    name = input("Enter student's name: ")
    # Validate age
    while True:
        try:
            age = int(input("Enter student's age: "))
            if age < 0:
                print("Age cannot be negative. Please try again.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a valid number for age.")
    
    # Validate marks
    while True:
        try:
            marks = float(input("Enter student's marks: "))
            if marks < 0:
                print("Marks cannot be negative. Please try again.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a valid number for marks.")
    
    students[name] = {'Age': age, 'Marks': marks}
    print(f"Student {name} added successfully.")

def view_all_students(students):
    if not students:
        print("No students to display.")
    else:
        for name, details in students.items():
            print(f"Name: {name}, Age: {details['Age']}, Marks: {details['Marks']}")

def search_student(students):
    name = input("Enter student's name to search: ")
    if name in students:
        details = students[name]
        print(f"Student found: Name: {name}, Age: {details['Age']}, Marks: {details['Marks']}")
    else:
        print("Student not found.")

def update_marks(students):
    name = input("Enter student's name to update marks: ")
    if name in students:
        while True:
            try:
                new_marks = float(input(f"Enter new marks for {name}: "))
                if new_marks < 0:
                    print("Marks cannot be negative. Please try again.")
                else:
                    students[name]['Marks'] = new_marks
                    print(f"Marks for {name} updated successfully.")
                    break
            except ValueError:
                print("Invalid input. Please enter a valid number for marks.")
    else:
        print("Student not found.")

def main():
    students = {}
    
    while True:
        display_menu()
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_all_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_marks(students)
        elif choice == '5':
            print("Exiting the system.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()