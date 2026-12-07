import numpy as np

print("=" *50)
print("      SCIENTIFIC DATA PROCESSING TOOL")
print("=" * 50)

# Step 1: Create a NumPy Array
n= int(input("How many readings do you want to enter? "))
reaadings = []

for i in range(n):
    value= float(input(f"Enter reading {i+1}: "))
    readings.append(value)

    # Convert list into NumPy array
    arr = np.array(readings)
    # Step 2: Display Array Details
    print("\n--- Array Details ---")

    print("Original Readings:", arr)
    print("Dimensions  (ndim):", arr.ndim)
    print("Shape:", arr.shape)
    print("Total Items (size):", arr.size)
    print("Data Type (dtype):", arr.dtype)

    # Create baseline array of zeros
    baseline = np.zeros(n)

    print("Baseline. (Zeros):", baseline)

    # Step 3: Adjust Readings
    print("\n--- Adjust Readings ---")

    offset = float(input("Enter adjustment value to add (e.g., 2.0): "))

    multiplier = float(input("Enter multiplier value to scale (e.g., 1.5): "))

    # Step 4: Apply Vectorized Arithmetic
    adjusted_add = arr + offset

    adjusted_scale = adjusted_add * multiplier

    # Step 5: Display Final Results
    print("\n--- Adjusted Arrays ---")

    print("After adding", offset, ":", adjusted_add)

    print("After multiplying by", multiplier, ":", adjusted_scale)

    print("=" * 50)
    print("     DATA PROCESSING COMPLETED")
    print("=" * 50)