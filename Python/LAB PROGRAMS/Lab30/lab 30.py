import csv
import pandas as pd
import os


filename = "campus_sales.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Month", "City", "Units_Sold", "Revenue"])
        writer.writerows([
            ["Jan", "Delhi", 120, 40000],
            ["Jan", "Pune", 90, 30000],
            ["Feb", "Delhi", 145, 48000],
            ["Feb", "Pune", 105, 34000],
            ["Mar", "Delhi", 170, 56000],
            ["Mar", "Pune", 115, 38000],
            ["Apr", "Delhi", 185, 61000],
            ["Apr", "Pune", 130, 43000],
        ])

print("=" * 40)
print("      STATISTICAL DATA ANALYSIS")
print("=" * 40)

df = pd.read_csv(filename)

print("\n--- Dataset ---")
print(df.to_string(index=False))

print("\n--- Numerical Column Statistics ---")
for col_name in ["Units_Sold", "Revenue"]:
    print(f"{col_name} -> Mean: {df[col_name].mean():.2f} | Max: {df[col_name].max()} | Min: {df[col_name].min()}")

col = input("\nSelect column (Units_Sold / Revenue): ").strip()

if col not in ["Units_Sold", "Revenue"]:
    print("Invalid column selected. Please choose 'Units_Sold' or 'Revenue'.")
else:
    print(f"\n--- Summary for '{col}' ---")
    print(f"Mean Value   : {df[col].mean():.2f}")
    print(f"Maximum Value: {df[col].max()}")
    print(f"Minimum Value: {df[col].min()}")

    max_idx = df[col].idxmax()
    min_idx = df[col].idxmin()

    print("\n--- Record with Highest Value ---")
    print(df.loc[max_idx].to_string())

    print("\n--- Record with Lowest Value ---")
    print(df.loc[min_idx].to_string())
print("=" * 40)
