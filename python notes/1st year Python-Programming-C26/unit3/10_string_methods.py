
# ==========================================
# UNIT 3 (FILE-10) - STRING METHODS
# ==========================================


# 1. Transformation Methods

name = " Sankar varma . "

upper_name = name.upper()
lower_name = name.lower()
capitalized_name = name.capitalize()
title_name = name.title()
swapped_name = name.swapcase()
casefolded_name = name.casefold()
replaced_name = name.replace("Sankar", "hello")
character_count = len(name)

print("--- Transformation Methods ---")
print("Upper:", upper_name)
print("Lower:", lower_name)
print("Capitalize:", capitalized_name)
print("Title:", title_name)
print("Swapcase:", swapped_name)
print("Casefold:", casefolded_name)
print("Replace:", replaced_name)
print("Length:", character_count)


# 2. Search and Location Methods

text = "worth varma worth"

find_result = text.find("var")
right_find_result = text.rfind("o", 2)
index_result = text.index("wort")
right_index_result = text.rindex("worth")
count_result = text.count("x")
starts_result = text.startswith("worth")
ends_result = text.endswith("varma")

print("\n--- Search and Location Methods ---")
print("find():", find_result)
print("rfind():", right_find_result)
print("index():", index_result)
print("rindex():", right_index_result)
print("count():", count_result)
print("startswith():", starts_result)
print("endswith():", ends_result)


# 3. Cleanup Methods - Stripping

text = "sankar varmas"

strip_result = text.strip(" s")
right_strip_result = text.rstrip(" s")
left_strip_result = text.lstrip("s")

print("\n--- Stripping Methods ---")
print("strip():", strip_result)
print("rstrip():", right_strip_result)
print("lstrip():", left_strip_result)


# 4. Padding and Alignment Methods

name = "APT"

center_result = name.center(6)
short_width = name.center(2 or 6)
negative_width = name.center(7 and -3)
wide_center = name.center(8)
small_width = name.center(1)

right_aligned = name.rjust(3)
left_aligned = name.ljust(3)

zero_filled = name.zfill(8)

print("\n--- Padding and Alignment Methods ---")
print("center(6):", repr(center_result))
print("center(2 or 6):", repr(short_width))
print("center(7 and -3):", repr(negative_width))
print("center(8):", repr(wide_center))
print("center(1):", repr(small_width))
print("rjust(3):", repr(right_aligned))
print("ljust(3):", repr(left_aligned))
print("zfill(8):", zero_filled)


# 5. Splitting and Joining Methods

sentence = "my name is varma"

words = sentence.split()
joined_sentence = " ".join(words)

print("\n--- Splitting and Joining ---")
print("split():", words)
print("join():", joined_sentence)


# ==========================================
# EXPECTED OUTPUT
# ==========================================
#
# --- Transformation Methods ---
# Upper:  SANKAR VARMA .
# Lower:  sankar varma .
# Capitalize:  sankar varma .
# Title:  Sankar Varma .
# Swapcase:  sANKAR VARMA .
# Casefold:  sankar varma .
# Replace:  hello varma .
# Length: 16
#
# --- Search and Location Methods ---
# find(): 6
# rfind(): 14
# index(): 0
# rindex(): 11
# count(): 0
# startswith(): True
# endswith(): False
#
# --- Stripping Methods ---
# strip(): ankar varma
# rstrip(): sankar varma
# lstrip(): ankar varmas
#
# --- Padding and Alignment Methods ---
# center(6): ' APT  '
# center(2 or 6): 'APT'
# center(7 and -3): 'APT'
# center(8): '  APT   '
# center(1): 'APT'
# rjust(3): 'APT'
# ljust(3): 'APT'
# zfill(8): 00000APT
#
# --- Splitting and Joining ---
# split(): ['my', 'name', 'is', 'varma']
# join(): my name is varma
