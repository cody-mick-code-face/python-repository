# ==========================================
# BIG O NOTATION STRESS TEST
# ==========================================

n = 20

numbers = [5, 3, 8, 1, 9, 2, 7, 4, 6]
values = [10, 20, 30, 40, 50]
empty_list = []
unique_values = {1, 2, 3, 4, 5}
lookup = {"a": 1, "b": 2, "c": 3}

# ==========================================
# SECTION 1: CONSTANT TIME
# Expected: O(1)
# ==========================================

x = 10
y = 20

if x < y:
    x = x + 1
else:
    y = y + 1

if x == 10:
    pass

if y > 5:
    pass

if x != y:
    pass

# ==========================================
# SECTION 2: LIST OPERATIONS
# ==========================================

numbers.append(10)
numbers.append(11)
numbers.append(12)

numbers.pop()
numbers.pop(0)

numbers.insert(0, 99)
numbers.insert(2, 88)

numbers.remove(88)

length = len(numbers)

# ==========================================
# SECTION 3: MEMBERSHIP TESTS
# ==========================================

if 5 in numbers:
    pass

if 100 in numbers:
    pass

if 3 in unique_values:
    pass

if 50 in unique_values:
    pass

if "a" in lookup:
    pass

if "z" in lookup:
    pass

# ==========================================
# SECTION 4: DICTIONARY OPERATIONS
# ==========================================

value_a = lookup.get("a")
value_b = lookup.get("b")

lookup.update({"d": 4})
lookup.update({"e": 5})

# ==========================================
# SECTION 5: BUILT-IN FUNCTIONS
# ==========================================

smallest = min(numbers)
largest = max(numbers)
total = sum(numbers)
count = len(numbers)

ordered = sorted(numbers)
reverse_ordered = sorted(numbers, reverse=True)

# ==========================================
# SECTION 6: SINGLE LOOPS
# Expected: O(n)
# ==========================================

for i in range(n):
    x = x + 1

for i in numbers:
    y = y + 1

for i in values:
    empty_list.append(i)

# ==========================================
# SECTION 7: WHILE LOOPS
# Expected: O(n)
# ==========================================

counter = 0

while counter < n:
    counter = counter + 1

index = 0

while index < len(numbers):
    index = index + 1

# ==========================================
# SECTION 8: NESTED LOOPS
# Expected: O(n^2)
# ==========================================

for i in range(n):
    for j in range(n):
        x = x + 1

for i in numbers:
    for j in values:
        y = y + 1

# ==========================================
# SECTION 9: TRIPLE NESTED LOOPS
# Expected: O(n^3)
# ==========================================

for i in range(n):
    for j in range(n):
        for k in range(n):
            x = x + 1

# ==========================================
# SECTION 10: QUADRUPLE NESTED LOOPS
# Expected: O(n^4)
# ==========================================

for i in range(n):
    for j in range(n):
        for k in range(n):
            for m in range(n):
                y = y + 1

# ==========================================
# SECTION 11: CONDITIONALS IN LOOPS
# ==========================================

for i in range(n):
    if i % 2 == 0:
        x = x + 1
    else:
        y = y + 1

for i in numbers:
    if i > 5:
        empty_list.append(i)
    else:
        pass

# ==========================================
# SECTION 12: NESTED CONDITIONALS
# ==========================================

for i in range(n):
    if i > 5:
        if i < 15:
            if i % 2 == 0:
                x = x + 1
            else:
                y = y + 1

# ==========================================
# SECTION 13: LIST OPERATIONS IN LOOPS
# ==========================================

result = []

for i in range(n):
    result.append(i)

for i in range(n):
    result.insert(0, i)

for i in range(n):
    if i in result:
        pass

# ==========================================
# SECTION 14: SET OPERATIONS IN LOOPS
# ==========================================

for i in range(n):
    if i in unique_values:
        x = x + 1

# ==========================================
# SECTION 15: DICTIONARY OPERATIONS IN LOOPS
# ==========================================

for i in range(n):
    value = lookup.get("a")

for i in range(n):
    if "b" in lookup:
        y = y + 1

# ==========================================
# SECTION 16: SORTING IN LOOPS
# Expected: O(n^2 log n) if list size grows with n
# ==========================================

for i in range(n):
    ordered = sorted(numbers)

# ==========================================
# SECTION 17: SUM IN LOOPS
# ==========================================

for i in range(n):
    total = sum(numbers)

# ==========================================
# SECTION 18: MIN AND MAX IN LOOPS
# ==========================================

for i in range(n):
    smallest = min(numbers)
    largest = max(numbers)

# ==========================================
# SECTION 19: MIXED COMPLEXITY
# ==========================================

for i in range(n):
    x = x + 1

for i in range(n):
    for j in range(n):
        y = y + 1

for i in range(n):
    for j in range(n):
        for k in range(n):
            x = x + 1

# ==========================================
# SECTION 20: COMPLEX COMBINATIONS
# ==========================================

for i in range(n):
    if i in unique_values:
        result.append(i)

    for j in range(n):
        if j in numbers:
            result.append(j)

        if j % 2 == 0:
            result.insert(0, j)

# ==========================================
# SECTION 21: WHILE INSIDE FOR
# ==========================================

for i in range(n):
    counter = 0

    while counter < n:
        counter = counter + 1

# ==========================================
# SECTION 22: FOR INSIDE WHILE
# ==========================================

counter = 0

while counter < n:
    for i in range(n):
        x = x + 1

    counter = counter + 1

# ==========================================
# SECTION 23: MULTIPLE INDEPENDENT LOOPS
# ==========================================

for i in range(n):
    pass

for i in range(n):
    pass

for i in range(n):
    pass

for i in range(n):
    pass

# ==========================================
# SECTION 24: FINAL COMBINED TEST
# ==========================================

final_results = []

for i in range(n):
    final_results.append(i)

    if i in unique_values:
        x = x + 1

    for j in range(n):
        final_results.insert(0, j)

        if j in numbers:
            y = y + 1

        for k in range(n):
            if k % 2 == 0:
                final_results.append(k)

            if k in lookup:
                pass

final_length = len(final_results)
final_sum = sum(final_results)
final_min = min(final_results)
final_max = max(final_results)
final_sorted = sorted(final_results)

print("STRESS TEST COMPLETE")