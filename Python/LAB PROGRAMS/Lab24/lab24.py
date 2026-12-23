import csv
import os

filename = "students_data.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        writer.writerows([
            [101, "Aman", "Python", 85],
            [102, "Riya", "Python", 92],
            [103, "Karan", "Python", 41],
            [104, "Neha", "Python", 78],
            [105, "Rohit", "Python", 38],
            [106, "Pooja", "Python", 67],
        ])

def print_students(title, rows):
    print(f"\n{title}")
    print(f"{'Roll No':<10}{'Name':<12}{'Subject':<12}{'Marks'}")
    print("-" * 45)
    for row in rows:
        print(f"{row['RollNo']:<10}{row['Name']:<12}{row['Subject']:<12}{row['Marks']}")
    print("-" * 45)

def read_all_students(filename):
    with open(filename, "r", newline="") as file:
        rows = list(csv.DictReader(file))
    print_students("----------- ALL ENROLLED STUDENTS -----------", rows)
    print(f"Total Records: {len(rows)}")

def filter_students_above_threshold(filename, threshold=50):
    qualified = []
    with open(filename, "r", newline="") as file:
        for row in csv.DictReader(file):
            if int(row["Marks"]) > threshold:
                qualified.append(row)
    print_students(f"-------- STUDENTS WITH MARKS > {threshold} --------", qualified)
    print(f"Qualified Students Count: {len(qualified)}")

print("=" * 40)
print("     STUDENT RESULT ANALYSIS SYSTEM")
print("=" * 40)

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        read_all_students(filename)
    elif choice == "2":
        filter_students_above_threshold(filename)
    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
