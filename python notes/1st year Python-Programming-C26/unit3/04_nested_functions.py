
# ==========================================
# UNIT 3 (FILE-4)- NESTED FUNCTIONS
# ==========================================

# 1. Addition Using Nested Functions

def calculate_addition(number1, number2):

    def add_numbers(first, second):
        return first + second

    return add_numbers(number1, number2) + 5


result = calculate_addition(10, 20)
print("Addition Result:", result)


# 2. Check Whether a Number Is Even or Odd

def check_even_odd(number):

    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


result = check_even_odd(6)
print("Number Type:", result)


# 3. Find Cube of a Number

def calculate_cube(number):
    return number ** 3


result = calculate_cube(3)
print("Cube:", result)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# Addition Result: 35
# Number Type: Even
# Cube: 27
