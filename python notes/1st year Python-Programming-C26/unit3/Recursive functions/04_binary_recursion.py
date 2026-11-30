
# ==========================================
# UNIT 3 - FILE 4: BINARY RECURSION
# ==========================================


# Program 1: Fibonacci using Binary Recursion

def fibonacci(number):
    if number <= 1:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)


print("--- Binary Recursion: Fibonacci Series ---")

for number in range(7):
    print(fibonacci(number), end=" ")

print()


# Program 2: Sum of numbers using Divide and Conquer

def range_sum(start, end):
    if start == end:
        return start

    middle = (start + end) // 2

    left_sum = range_sum(start, middle)
    right_sum = range_sum(middle + 1, end)

    return left_sum + right_sum


print("\n--- Binary Recursion: Sum of Numbers ---")
print("Sum:", range_sum(1, 10))


# Program 3: Sum of even numbers using Binary Recursion

def even_sum(start, end):
    if start > end:
        return 0

    if start == end:
        return start if start % 2 == 0 else 0

    middle = (start + end) // 2

    left_sum = even_sum(start, middle)
    right_sum = even_sum(middle + 1, end)

    return left_sum + right_sum


print("\n--- Binary Recursion: Sum of Even Numbers ---")
print("Sum:", even_sum(1, 10))


# Program 4: Count even numbers using Binary Recursion

def count_even(start, end):
    if start > end:
        return 0

    if start == end:
        return 1 if start % 2 == 0 else 0

    middle = (start + end) // 2

    left_count = count_even(start, middle)
    right_count = count_even(middle + 1, end)

    return left_count + right_count


print("\n--- Binary Recursion: Count Even Numbers ---")
print("Count:", count_even(1, 10))


# Program 5: Find the largest number using Binary Recursion

def largest_in_range(start, end):
    if start == end:
        return start

    middle = (start + end) // 2

    left_largest = largest_in_range(start, middle)
    right_largest = largest_in_range(middle + 1, end)

    return max(left_largest, right_largest)


print("\n--- Binary Recursion: Largest Number ---")
print("Largest number:", largest_in_range(3, 10))


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Binary Recursion: Fibonacci Series ---
# 0 1 1 2 3 5 8
#
# --- Binary Recursion: Sum of Numbers ---
# Sum: 55
#
# --- Binary Recursion: Sum of Even Numbers ---
# Sum: 30
#
# --- Binary Recursion: Count Even Numbers ---
# Count: 5
#
# --- Binary Recursion: Largest Number ---
# Largest number: 10
