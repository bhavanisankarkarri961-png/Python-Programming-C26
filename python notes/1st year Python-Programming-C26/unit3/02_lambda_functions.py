
# ==========================================
# UNIT 3 (FILE-2) - LAMBDA FUNCTIONS
# ==========================================

# 1. Simple Lambda Function

add_five = lambda number: number + 5

result = add_five(5)
print("Addition Result:", result)


# 2. Sorting People by Age Using Lambda

people = [
    ("Varma", 16),
    ("Balu", 20),
    ("Sai", 14)
]

sorted_people = sorted(people, key=lambda person: person[1])

print("People Sorted by Age:", sorted_people)


# 3. Sorting Employees by ID Using Lambda

employees = [
    (108, "Varma"),
    (110, "Anil"),
    (116, "Ravi")
]

sorted_employees = sorted(
    employees,
    key=lambda employee: employee[0],
    reverse=True
)

print("Employees Sorted by ID:", sorted_employees)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# Addition Result: 10
#
# People Sorted by Age:
# [('Sai', 14), ('Varma', 16), ('Balu', 20)]
#
# Employees Sorted by ID:
# [(116, 'Ravi'), (110, 'Anil'), (108, 'Varma')]
