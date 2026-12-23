def search_keyword(filename, keyword):
    total = 0

    with open(filename, "r") as file:
        for line_number, line in enumerate(file, start=1):
            count = line.lower().count(keyword.lower())

            if count > 0:
                print("Line", line_number, "(", count, "match):", line.strip())
                total = total + count

    print("Total occurrences of", keyword, ":", total)

    with open("log.txt", "a") as log:
        log.write("Searched for: " + keyword + " | Total occurrences: " + str(total) + "\n")


def display_document(filename):
    with open(filename, "r") as file:
        print("\n--- Full Report Document ---")
        for line_number, line in enumerate(file, start=1):
            print(line_number, "|", line.strip())

    with open("log.txt", "a") as log:
        log.write("Viewed full document\n")


filename = "report.txt"

while True:
    print("\nKEYWORD SEARCH UTILITY")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        keyword = input("Enter keyword to search: ")
        search_keyword(filename, keyword)

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        with open("log.txt", "a") as log:
            log.write("Program exited\n")
        break

    else:
        print("Invalid choice. Please try again.")
        with open("log.txt", "a") as log:
            log.write("Invalid menu choice: " + choice + "\n")
