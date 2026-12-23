
# Lab 17 - Student Records Handling

# 1. Data Setup
students = {
    "101": {
        "Name": "Aman",
        "Marks": [85, 90, 78]
    },
    "102": {
        "Name": "Riya",
        "Marks": [92, 88, 95]
    },
    "103": {
        "Name": "Karan",
        "Marks": [74, 80, 82]
    }
}


# 2. Function to Calculate Total and Average
def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average


# 3. Function to Display Student Details
def display_student(roll, student):
    total, average = calculate_results(student["Marks"])

    print(
        f"Roll No: {roll} | Name: {student['Name']} "
        f"| Marks: {student['Marks']} "
        f"| Total: {total} | Average: {average:.2f}%"
    )


# 4. Function to Add New Student
def add_student(records, roll, name, marks):

    if roll in records:
        print("[ERROR] Roll Number already exists!")
    else:
        records[roll] = {
            "Name": name,
            "Marks": marks
        }
        print(f"[SUCCESS] Student '{name}' (Roll No: {roll}) added successfully!")


# 5. Main Menu
while True:

    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice = input("\nEnter choice (1-4): ")

    # Choice 1: Display All Students
    if choice == "1":

        print("\n--- All Student Records ---")

        for roll, student in students.items():
            display_student(roll, student)

        print("Total Students:", len(students))

    # Choice 2: Add New Student
    elif choice == "2":

        print("\n--- Add New Student ---")

        roll = input("Enter Student Roll Number: ")
        name = input("Enter Student Name: ")

        marks = []

        for i in range(1, 4):
            mark = int(input(f"Enter marks for Subject {i}: "))
            marks.append(mark)

        add_student(students, roll, name, marks)

    # Choice 3: Search Student
    elif choice == "3":

        roll = input("Enter Roll Number to search: ")

        if roll in students:
            print("[RECORD FOUND]")
            display_student(roll, students[roll])
        else:
            print(f"[ERROR] No student found with Roll Number '{roll}'.")

    # Choice 4: Exit
    elif choice == "4":

        print("Thank you for using the Student Records System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter between 1 and 4.")
