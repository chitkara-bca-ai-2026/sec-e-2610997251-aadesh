import csv
import pandas as pd

filename = "sales_data.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Txn_ID", "Customer", "City", "Category", "Amount"])
        writer.writerows([
            ["T101", "Aman", "Delhi", "Electronics", 3200],
            ["T102", "Riya", "Pune", "Stationery", 450],
            ["T103", "Karan", "Delhi", "Furniture", 4500],
            ["T104", "Neha", "Chandigarh", "Electronics", 1800],
            ["T105", "Vikram", "Pune", "Electronics", 2500],
            ["T106", "Simran", "Delhi", "Stationery", 750],
            ["T107", "Kabir", "Chandigarh", "Furniture", 3900],
            ["T108", "Ananya", "Pune", "Stationery", 1200],
        ])

print("=" * 40)
print("          SALES DATA ANALYSIS")
print("=" * 40)

df = pd.read_csv(filename)

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))

print("\nDataset Shape:", df.shape)
print("First 5 Rows :")
print(df.head().to_string(index=False))

min_amt = float(input("\nEnter minimum amount to filter: "))
amt_filtered = df[df["Amount"] >= min_amt]

print(f"\n--- 2. Transactions with Amount >= {min_amt:.2f} ---")
if amt_filtered.empty:
    print("No matching transactions found.")
else:
    print(amt_filtered.to_string(index=False))
print("Total Matching Records:", len(amt_filtered))

city = input("\nEnter City name to filter: ").strip()
city_amt_filtered = df[(df["City"] == city) & (df["Amount"] >= min_amt)]

print(f"\n--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
if city_amt_filtered.empty:
    print("No matching transactions found.")
else:
    print(city_amt_filtered.to_string(index=False))
print("Total Matching Records:", len(city_amt_filtered))
print("=" * 40)
