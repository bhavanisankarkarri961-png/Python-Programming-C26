
# ==========================================
# UNIT 3 - FILE 1: NORMAL RECURSION
# ==========================================


# Program 1: Print numbers from 5 to 1

def print_descending(number):
    if number == 0:
        return

    print(number)
    print_descending(number - 1)


print("--- Normal Recursion: Descending Order ---")
print_descending(5)


# Program 2: Print numbers from 1 to 5

def print_ascending(number):
    if number == 6:
        return

    print(number)
    print_ascending(number + 1)


print("\n--- Normal Recursion: Ascending Order ---")
print_ascending(1)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Normal Recursion: Descending Order ---
# 5
# 4
# 3
# 2
# 1
#
# --- Normal Recursion: Ascending Order ---
# 1
# 2
# 3
# 4
# 5
