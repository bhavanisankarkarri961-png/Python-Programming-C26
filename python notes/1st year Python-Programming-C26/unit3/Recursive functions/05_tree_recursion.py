
# ==========================================
# UNIT 3 - FILE 5: TREE RECURSION
# ==========================================


# Program 1: Tree Recursion

def tree_recursion(number):
    if number <= 0:
        return

    print(number, end=" ")

    # Three recursive calls
    tree_recursion(number - 1)
    tree_recursion(number - 2)
    tree_recursion(number - 3)


print("--- Tree Recursion ---")
tree_recursion(3)
print()


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Tree Recursion ---
# 3 2 1 1
