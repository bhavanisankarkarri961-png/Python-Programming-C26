
# ==========================================
# UNIT 3 (FILE-7) - PYTHON PACKAGES
# ==========================================

# Import modules from the college_apps package

from college_apps import attendance, marks


# 1. Calculate Absent Days

total_days = 30
present_days = 26

absent_days = attendance.calculate_absences(
    total_days, present_days
)

print("Absent Days:", absent_days)


# 2. Calculate Total Marks

subject_marks = [85, 90, 78, 92, 88]

total_marks = marks.calculate_total(subject_marks)

print("Total Marks:", total_marks)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# Absent Days: 4
# Total Marks: 433
