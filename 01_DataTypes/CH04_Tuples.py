"""
=====================================================
PYTHON TUPLES – COMPLETE RULES WITH EXAMPLES
Author: For learning & interview mastery
=====================================================
"""

print("\n========== 1. TUPLE CREATION RULES ==========")

# Normal tuple
t1 = (1, 2, 3)
print("t1:", t1, type(t1))

# Parentheses optional
t2 = 1, 2, 3
print("t2:", t2, type(t2))

# Empty tuple
t3 = ()
print("t3:", t3, type(t3))

# Single element tuple (comma is mandatory)
t4 = (10)
t5 = (10,)
print("t4 (no comma):", t4, type(t4))
print("t5 (with comma):", t5, type(t5))


print("\n========== 2. ORDERED COLLECTION ==========")

t = (10, 20, 30)
print("First element:", t[0])
print("Last element:", t[-1])


print("\n========== 3. IMMUTABILITY RULE ==========")

t = (1, 2, 3)
print("Original tuple:", t)

try:
    t[0] = 99
except TypeError as e:
    print("Error while modifying tuple:", e)


print("\n========== 4. TUPLE WITH MUTABLE ELEMENTS ==========")

t = (1, [2, 3], 4)
print("Before mutation:", t)

t[1].append(99)
print("After mutating inner list:", t)

print("Tuple ID remains same:", id(t))


print("\n========== 5. IDENTITY VS VALUE ==========")

t = (1, 2, 3)
print("Tuple:", t)
print("Tuple ID:", id(t))

t = t + (4,)
print("New tuple after concatenation:", t)
print("New tuple ID:", id(t))


print("\n========== 6. ALLOWED OPERATIONS ==========")

t = (1, 2, 3, 4)

# Access
print("Access t[1]:", t[1])

# Slicing
print("Slice t[1:3]:", t[1:3])

# Concatenation
print("Concatenation:", (1, 2) + (3, 4))

# Repetition
print("Repetition:", (1, 2) * 3)

# Membership
print("Is 3 in t?", 3 in t)


print("\n========== 7. TUPLE METHODS ==========")

t = (1, 2, 2, 3, 2)
print("Count of 2:", t.count(2))
print("Index of 3:", t.index(3))


print("\n========== 8. TUPLE PACKING & UNPACKING ==========")

# Packing
packed = 10, 20, 30
print("Packed tuple:", packed)

# Unpacking
a, b, c = packed
print("Unpacked values:", a, b, c)

# Extended unpacking
x, *y, z = (1, 2, 3, 4, 5)
print("x:", x)
print("y:", y)
print("z:", z)


print("\n========== 9. TUPLE AS FUNCTION RETURN ==========")

def get_stats():
    return 100, 200, 300

result = get_stats()
print("Returned tuple:", result)

a, b, c = get_stats()
print("Unpacked return values:", a, b, c)


print("\n========== 10. HASHABILITY RULE ==========")

# Hashable tuple
t1 = (1, 2, 3)
print("Hashable tuple hash:", hash(t1))

# Non-hashable tuple
t2 = (1, [2, 3])
try:
    hash(t2)
except TypeError as e:
    print("Unhashable tuple error:", e)


print("\n========== 11. TUPLE AS DICTIONARY KEY ==========")

d = {(1, 2): "Point A", (3, 4): "Point B"}
print("Dictionary with tuple keys:", d)


print("\n========== 12. NESTED TUPLES ==========")

nested = ((1, 2), (3, 4))
print("Nested tuple:", nested)
print("Nested tuple is fully immutable and hashable")


print("\n========== 13. COMMON TRAPS ==========")

# Trap 1: Missing comma
x = (5)
y = (5,)
print("x:", x, type(x))
print("y:", y, type(y))

# Trap 2: Expecting append
try:
    y.append(10)
except AttributeError as e:
    print("Tuple has no append():", e)


print("\n========== 14. ITERATION ==========")

t = (10, 20, 30)
for item in t:
    print("Iterated value:", item)


print("\n========== 15. WHEN TO USE TUPLES ==========")

coordinates = (12.97, 77.59)
rgb = (255, 0, 0)
config = ("localhost", 8080, True)

print("Coordinates:", coordinates)
print("RGB:", rgb)
print("Config:", config)


print("\n========== END OF TUPLE RULES DEMO ==========")
