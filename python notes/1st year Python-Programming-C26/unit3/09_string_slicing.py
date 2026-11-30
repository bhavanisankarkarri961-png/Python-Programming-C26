
# ==========================================
# UNIT 3 (FILE-9) - STRING SLICING
# ==========================================


# 1. String Slicing

name = "varma"

# Syntax: string[start:end:step]

slice_1 = name[::1]
slice_2 = name[:]
slice_3 = name[0:0]
slice_4 = name[1:]
slice_5 = name[:5]
slice_6 = name[2:4]
slice_7 = name[-1:1]
slice_8 = name[-1:1:1]
slice_9 = name[-1:1:-1]

print("--- String Slicing ---")

print("Normal Order:", slice_1)
print("Complete String:", slice_2)
print("Empty String:", slice_3)
print("From Index 1:", slice_4)
print("First 5 Characters:", slice_5)
print("Index 2 to 3:", slice_6)
print("Negative Slicing:", slice_7)
print("Negative Slicing with Step 1:", slice_8)
print("Reverse Slicing:", slice_9)


# 2. Deleting a String Variable

student_name = "varma"

del student_name

# Uncomment the next line to observe NameError:
# print(student_name)


# 3. Updating a String Using replace()

message = "hello, varma"

updated_message = message.replace("varma", "sankar")

print("\n--- String Updating ---")
print("Updated Message:", updated_message)


# 4. Updating a String Using Slicing

devotional_name = "hare krishna"

devotional_name = devotional_name[:5] + "rama"

print("Updated String:", devotional_name)


# 5. Escape Sequences

print("\n--- Escape Sequences ---")

# \n - New line
print("hare krishna\nhare rama")

# \t - Horizontal tab
print("hare krishna\thare rama")

# \" - Double quotation mark
print('hare krishna"hare rama"')

# \\ - Backslash
print("hare krishna\\hare rama")


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- String Slicing ---
# Normal Order: varma
# Complete String: varma
# Empty String:
# From Index 1: arma
# First 5 Characters: varma
# Index 2 to 3: rm
# Negative Slicing:
# Negative Slicing with Step 1:
# Reverse Slicing: amrav
#
# --- String Updating ---
# Updated Message: hello, sankar
# Updated String: hare rama
#
# --- Escape Sequences ---
# hare krishna
# hare rama
# hare krishna    hare rama
# hare krishna"hare rama"
# hare krishna\hare rama
