
# ==========================================
# UNIT 3 (FILE-6) - MODULES
# ==========================================

# 1. Import the Complete Module

import tasks3

print("--- Import Complete Module ---")
print("Number Type:", tasks3.check_even_odd(8))
print("Cube:", tasks3.calculate_cube(3))


# 2. Import Specific Functions

from tasks3 import check_even_odd, calculate_cube

print("\n--- Import Specific Functions ---")
print("Number Type:", check_even_odd(7))
print("Cube:", calculate_cube(4))


# 3. Import Module Using an Alias

import tasks3 as t

print("\n--- Import Module Using Alias ---")
print("Number Type:", t.check_even_odd(10))


# 4. Import Function Using an Alias

from tasks3 import calculate_cube as cube

print("\n--- Import Function Using Alias ---")
print("Cube:", cube(5))


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Import Complete Module ---
# Number Type: Even
# Cube: 27
#
# --- Import Specific Functions ---
# Number Type: Odd
# Cube: 64
#
# --- Import Module Using Alias ---
# Number Type: Even
#
# --- Import Function Using Alias ---
# Cube: 125
