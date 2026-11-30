
# ==========================================
# UNIT 3 (FILE-3) - MAP, FILTER, SORTED AND REDUCE
# ==========================================

from functools import reduce


# 1. map() - Find cubes of numbers

numbers = [5, 10, 15, 20]

cubes = list(map(lambda number: number ** 3, numbers))

print("Cubes:", cubes)


# 2. filter() - Filter numbers greater than 10

numbers = [12, 5, 18, 7, 25, 30]

filtered_numbers = list(
    filter(lambda number: number > 10, numbers)
)

print("Numbers Greater Than 10:", filtered_numbers)


# 3. sorted() - Sort numbers in descending order

numbers = [85, 45, 92, 67, 53]

descending_numbers = sorted(numbers, reverse=True)

print("Descending Order:", descending_numbers)


# 4. reduce() - Find the product of all numbers

values = [1, 2, 3, 4, 5]

product = reduce(lambda first, second: first * second, values)

print("Product:", product)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# Cubes: [125, 1000, 3375, 8000]
#
# Numbers Greater Than 10: [12, 18, 25, 30]
#
# Descending Order: [92, 85, 67, 53, 45]
#
# Product: 120
