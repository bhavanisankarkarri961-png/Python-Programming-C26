
# ==========================================
# UNIT 3 (FILE-5) - SCOPE OF VARIABLES
# ==========================================

# 1. Global and Local Variables

global_value = 20


def display_scope():
    local_value = 10

    print("Global Variable:", global_value)
    print("Local Variable:", local_value)


print("--- Scope of Variables ---")
display_scope()


# 2. Modifying a Global Variable

total_marks = 75


def add_grace_marks():
    global total_marks
    total_marks = total_marks + 5


print("\n--- Global Variable Modification ---")

print("Before Adding Grace Marks:", total_marks)

add_grace_marks()

print("After Adding Grace Marks:", total_marks)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Scope of Variables ---
# Global Variable: 20
# Local Variable: 10
#
# --- Global Variable Modification ---
# Before Adding Grace Marks: 75
# After Adding Grace Marks: 80
