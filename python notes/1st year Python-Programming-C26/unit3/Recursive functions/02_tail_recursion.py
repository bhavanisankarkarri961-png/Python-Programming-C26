
# ==========================================
# UNIT 3 - FILE 2: TAIL RECURSION
# ==========================================


# Program 1: Factorial using Tail Recursion

def factorial_tail(number, result=1):
    if number == 0 or number == 1:
        return result

    return factorial_tail(number - 1, result * number)


print("--- Tail Recursion: Factorial ---")

for number in range(1, 6):
    print(f"Factorial of {number}: {factorial_tail(number)}")


# Program 2: Sum of digits using Tail Recursion

def sum_of_digits(number, total=0):
    if number == 0:
        return total

    digit = number % 10
    return sum_of_digits(number // 10, total + digit)


print("\n--- Tail Recursion: Sum of Digits ---")
print("Sum of digits:", sum_of_digits(1234))


# Program 3: Reverse a number using Tail Recursion

def reverse_number(number, result=0):
    if number == 0:
        return result

    digit = number % 10
    return reverse_number(number // 10, result * 10 + digit)


print("\n--- Tail Recursion: Reverse Number ---")
print("Reversed number:", reverse_number(12345))


# Program 4: GCD using Trial Divisors

def gcd_by_divisor(a, b, divisor=1):
    if divisor > min(a, b):
        return 1

    if a % divisor == 0 and b % divisor == 0:
        return max(
            divisor,
            gcd_by_divisor(a, b, divisor + 1)
        )

    return gcd_by_divisor(a, b, divisor + 1)


print("\n--- Tail Recursion: GCD Using Divisors ---")
print("GCD:", gcd_by_divisor(12, 18))


# Program 5: GCD using Euclidean Algorithm

def gcd_euclidean(a, b):
    if b == 0:
        return a

    return gcd_euclidean(b, a % b)


print("\n--- Tail Recursion: Euclidean GCD ---")
print("GCD:", gcd_euclidean(48, 18))


# Program 6: Fibonacci Series using Tail Recursion

def fibonacci_tail(count, first=0, second=1):
    if count == 0:
        return

    print(first, end=" ")
    fibonacci_tail(count - 1, second, first + second)


print("\n--- Tail Recursion: Fibonacci Series ---")
fibonacci_tail(7)
print()


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Tail Recursion: Factorial ---
# Factorial of 1: 1
# Factorial of 2: 2
# Factorial of 3: 6
# Factorial of 4: 24
# Factorial of 5: 120
#
# --- Tail Recursion: Sum of Digits ---
# Sum of digits: 10
#
# --- Tail Recursion: Reverse Number ---
# Reversed number: 54321
#
# --- Tail Recursion: GCD Using Divisors ---
# GCD: 6
#
# --- Tail Recursion: Euclidean GCD ---
# GCD: 6
#
# --- Tail Recursion: Fibonacci Series ---
# 0 1 1 2 3 5 8
