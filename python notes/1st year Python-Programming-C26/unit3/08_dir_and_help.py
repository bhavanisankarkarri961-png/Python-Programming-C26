
# ==========================================
# UNIT 3 (FILE-8) - DIR() AND HELP()
# ==========================================

# 1. dir() with String

print("--- String Methods ---")
print(dir("hello"))


# 2. dir() with List

print("\n--- List Methods ---")
print(dir([10, 20, 30]))


# 3. dir() with Tuple

print("\n--- Tuple Methods ---")
print(dir((10, 20, 30)))


# 4. dir() with Dictionary

print("\n--- Dictionary Methods ---")
print(dir({"name": "Varma", "age": 16}))


# 5. help() with String

print("\n--- Help for String Upper Method ---")
help(str.upper)


# 6. help() with List

print("\n--- Help for List Append Method ---")
help(list.append)


# ==========================================
# EXPECTED OUTPUT (SAMPLE)
# ==========================================
#
# --- String Methods ---
# ['__add__', '__class__', ..., 'upper', 'lower', ...]
#
# --- List Methods ---
# ['__add__', '__class__', ..., 'append', 'sort', ...]
#
# --- Tuple Methods ---
# ['__add__', '__class__', ..., 'count', 'index', ...]
#
# --- Dictionary Methods ---
# ['__class__', ..., 'get', 'items', 'keys', 'values', ...]
#
# --- Help for String Upper Method ---
# Help on method_descriptor:
# upper(self, /)
#     Return a copy of the string converted to uppercase.
#
# --- Help for List Append Method ---
# Help on method_descriptor:
# append(self, object, /)
#     Append object to the end of the list.
#
# Note: Actual dir() and help() outputs may vary
# depending on your Python version.
