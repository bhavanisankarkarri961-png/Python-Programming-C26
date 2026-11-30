
# ==========================================
# UNIT 3 (FILE-1) - FUNCTION ARGUMENTS 
# ==========================================

# 1. Default Arguments

def display_employee(employee_name, company="TCS"):
    """Display employee details."""
    print(f"Employee Name: {employee_name}")
    print(f"Company Name: {company}")


display_employee("Ram")
display_employee("Ravi", "Google")


# 2. Keyword Arguments

def display_student(roll_number, name, branch):
    """Display student details."""
    print(f"Name: {name}")
    print(f"Branch: {branch}")
    print(f"Roll Number: {roll_number}")


display_student(name="Varma", branch="DCME", roll_number=57)


# 3. Variable-Length Arguments (*args)

def display_names(*names):
    """Display multiple names."""
    for name in names:
        print(name, end=", ")
    print()


display_names("Hi", "Bhavani", "Sankar", "Varma")


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# Employee Name: Ram
# Company Name: TCS
# Employee Name: Ravi
# Company Name: Google
#
# Name: Varma
# Branch: DCME
# Roll Number: 57
#
# Hi, Bhavani, Sankar, Varma,

