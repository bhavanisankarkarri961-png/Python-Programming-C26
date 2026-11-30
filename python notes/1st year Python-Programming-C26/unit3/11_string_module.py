
# ==========================================
# UNIT 3 (FILE-11) - ID() AND STRING MODULE
# ==========================================


# 1. id() - Get the Identity of an Object

name = "varma"

memory_location_1 = id(name)
memory_location_2 = id(name)

print("--- Object Identity ---")
print("Object ID:", id(name))
print("First ID:", memory_location_1)
print("Second ID:", memory_location_2)


# 2. Python String Module

import string

alphabets = string.ascii_letters
lowercase_letters = string.ascii_lowercase
uppercase_letters = string.ascii_uppercase
special_characters = string.punctuation
digits = string.digits

print("\n--- Python String Module ---")
print("All Alphabets:", alphabets)
print("Lowercase Letters:", lowercase_letters)
print("Uppercase Letters:", uppercase_letters)
print("Special Characters:", special_characters)
print("Digits:", digits)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Object Identity ---
# Object ID: (Python-generated integer)
# First ID: (same integer as Object ID)
# Second ID: (same integer as Object ID)
#
# --- Python String Module ---
# All Alphabets: abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ
# Lowercase Letters: abcdefghijklmnopqrstuvwxyz
# Uppercase Letters: ABCDEFGHIJKLMNOPQRSTUVWXYZ
# Special Characters: !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
# Digits: 0123456789
#
# Note: Object IDs vary between program executions.
