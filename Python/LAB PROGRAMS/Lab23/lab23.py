def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(name + "," + str(marks) + "\n")

    print("Record for", name, "stored successfully.")


def display_and_calculate_average(filename):
    try:
        file = open(filename, "r")
    except FileNotFoundError:
        print("File not found.")
        return

    total_marks = 0
    total_students = 0

    print("\n------------- STUDENT MARKS LEDGER -------------")
    print("No.   Student Name       Marks Obtained")
    print("-----------------------------------------------")

    for line in file:
        data = line.strip().split(",")

        if len(data) == 2:
            name = data[0]
            marks = int(data[1])

            total_students = total_students + 1
            total_marks = total_marks + marks

            print(total_students, "    ", name, "              ", marks)

    file.close()

    if total_students == 0:
        print("No student records found.")
    else:
        average = total_marks / total_students

        print("-----------------------------------------------")
        print("Total Students:", total_students)
        print("Total Marks:", total_marks)
        print("Class Average: {:.2f}".format(average))


filename = "student_marks.txt"

while True:
    print("\nSTUDENT MARKS FILE HANDLING TOOL")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        display_and_calculate_average(filename)

    elif choice == "2":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks (0-100): "))

        if marks >= 0 and marks <= 100:
            store_student(filename, name, marks)
        else:
            print("Invalid marks. Enter marks between 0 and 100.")

    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
