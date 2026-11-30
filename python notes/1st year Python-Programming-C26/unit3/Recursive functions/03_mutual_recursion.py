
# ==========================================
# UNIT 3 - FILE 3: MUTUAL RECURSION
# ==========================================


# Program 1: Print numbers from 5 to 1

def print_first(number):
    if number == 0:
        return

    print(number)
    print_second(number - 1)


def print_second(number):
    if number == 0:
        return

    print(number)
    print_first(number - 1)


print("--- Mutual Recursion: Descending Order ---")
print_second(5)


# Program 2: Find the sum of numbers from 1 to 5

total = 0


def calculate_sum_first(number):
    global total

    if number == 0:
        return

    total += number
    calculate_sum_second(number - 1)


def calculate_sum_second(number):
    global total

    if number == 0:
        return

    total += number
    calculate_sum_first(number - 1)


calculate_sum_first(5)

print("\n--- Mutual Recursion: Sum ---")
print("Sum:", total)


# Program 3: Factorial using a global variable

factorial_result = 1


def factorial_first(number):
    global factorial_result

    if number <= 1:
        return

    factorial_result *= number
    factorial_second(number - 1)


def factorial_second(number):
    global factorial_result

    if number <= 1:
        return

    factorial_result *= number
    factorial_first(number - 1)


factorial_first(5)

print("\n--- Mutual Recursion: Factorial Using Global ---")
print("Factorial:", factorial_result)


# Program 4: Factorial using return statements

def factorial_return_first(number):
    if number == 0:
        return 1

    return number * factorial_return_second(number - 1)


def factorial_return_second(number):
    if number == 0:
        return 1

    return number * factorial_return_first(number - 1)


print("\n--- Mutual Recursion: Factorial Using Return ---")
print("Factorial:", factorial_return_second(5))


# Program 5: Check Even or Odd using mutual recursion

def is_even(number):
    if number == 0:
        return True

    return is_odd(number - 1)


def is_odd(number):
    if number == 0:
        return False

    return is_even(number - 1)


print("\n--- Mutual Recursion: Even or Odd ---")
print("Is 6 Even?", is_even(6))
print("Is 2 Odd?", is_odd(2))


# Program 6: Fibonacci series using mutual recursion

def fibonacci_first(number):
    if number == 0 or number == 1:
        return number

    return (
        fibonacci_second(number - 1)
        + fibonacci_first(number - 2)
    )


def fibonacci_second(number):
    if number == 0 or number == 1:
        return number

    return (
        fibonacci_first(number - 1)
        + fibonacci_second(number - 2)
    )


print("\n--- Mutual Recursion: Fibonacci Series ---")

for index in range(7):
    print(fibonacci_first(index), end=" ")

print()


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Mutual Recursion: Descending Order ---
# 5
# 4
# 3
# 2
# 1
#
# --- Mutual Recursion: Sum ---
# Sum: 15
#
# --- Mutual Recursion: Factorial Using Global ---
# Factorial: 120
#
# --- Mutual Recursion: Factorial Using Return ---
# Factorial: 120
#
# --- Mutual Recursion: Even or Odd ---
# Is 6 Even? True
# Is 2 Odd? True
#
# --- Mutual Recursion: Fibonacci Series ---
# 0 1 1 2 3 5 8
