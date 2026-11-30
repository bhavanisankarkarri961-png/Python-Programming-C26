
# ==========================================
# UNIT 3 (FILE-12) - PYTHON ARRAYS
# ==========================================

import array


# 1. Creating an Array

numbers = array.array("i", [6, 2, 6, 5, 3])

print("--- Creating an Array ---")
print("Original Array:", numbers)


# 2. Accessing Array Elements Using index()

element_index = numbers.index(6, 2)

print("\n--- Accessing Array Elements ---")
print("Index of 6 Starting from Index 2:", element_index)


# 3. Adding Elements Using append()

append_result = numbers.append(6)

print("\n--- Append Method ---")
print("Append Return Value:", append_result)
print("Array After Append:", numbers)


# 4. Removing Elements Using remove()

numbers.remove(6)

print("\n--- Remove Method ---")
print("Array After Remove:", numbers)


# 5. Inserting Elements Using insert()

numbers.insert(2, 3)

print("\n--- Insert Method ---")
print("Array After Insert:", numbers)


# 6. Removing Elements Using pop()

numbers.pop()

print("\n--- Pop Method ---")
print("Array After pop():", numbers)

numbers.pop(3)

print("Array After pop(3):", numbers)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Creating an Array ---
# Original Array: array('i', [6, 2, 6, 5, 3])
#
# --- Accessing Array Elements ---
# Index of 6 Starting from Index 2: 2
#
# --- Append Method ---
# Append Return Value: None
# Array After Append: array('i', [6, 2, 6, 5, 3, 6])
#
# --- Remove Method ---
# Array After Remove: array('i', [2, 6, 5, 3, 6])
#
# --- Insert Method ---
# Array After Insert: array('i', [2, 6, 3, 5, 3, 6])
#
# --- Pop Method ---
# Array After pop(): array('i', [2, 6, 3, 5, 3])
# Array After pop(3): array('i', [2, 6, 3, 3])
