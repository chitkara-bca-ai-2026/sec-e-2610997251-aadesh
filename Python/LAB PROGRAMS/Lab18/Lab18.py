
# Lab 18 - Mathematics Learning Tool

# 1. Recursive Function for Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# 2. Recursive Function for Fibonacci Series
def fibonacci(n):
    if n == 0 or n == 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# 3. Main Menu
while True:

    print("\n==============================")
    print("    MATHEMATICS LEARNING TOOL")
    print("==============================")

    print("\nSelect an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    # Choice 1: Calculate Factorial
    if choice == "1":

        n = int(input("Enter a non-negative integer: "))

        if n < 0:
            print("[ERROR] Please enter a non-negative integer.")
        else:
            result = factorial(n)
            print(f"[RESULT] Factorial of {n} ({n}!) = {result}")

    # Choice 2: Generate Fibonacci Series
    elif choice == "2":

        terms = int(input("Enter number of terms to generate: "))

        if terms < 0:
            print("[ERROR] Please enter a non-negative number.")
        else:
            series = []

            for i in range(terms):
                series.append(fibonacci(i))

            print(f"[RESULT] Fibonacci series ({terms} terms): {series}")

    # Choice 3: Exit
    elif choice == "3":

        print("Thank you for using the Mathematics Learning Tool. Goodbye!")
        break

    # Invalid Choice
    else:
        print("[ERROR] Invalid choice! Please enter 1, 2, or 3.")
