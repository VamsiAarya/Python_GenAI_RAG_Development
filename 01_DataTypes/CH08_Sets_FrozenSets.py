"""
===========================================================
PYTHON SET – COMPLETE RULES & BEHAVIOR DEMONSTRATION SCRIPT
Author: Interview / Deep Learning Reference
===========================================================

This script demonstrates:
1. What a set is
2. Unordered nature
3. Uniqueness rule
4. Hashable-only elements
5. Mutable container behavior
6. Creation methods
7. Add / Update / Remove operations
8. Membership testing
9. Mathematical set operations
10. Subset & superset
11. Equality rules
12. frozenset behavior
13. Common interview traps
===========================================================
"""

print("\n================= 1. WHAT IS A SET =================")
s = {1, 2, 3}
print("Set:", s)
print("Type:", type(s))


print("\n================= 2. UNORDERED NATURE =================")
s = {10, 20, 30, 40}
print("Set printed multiple times:")
print(s)
print(s)
print("Note: Order is NOT guaranteed")

# Uncommenting below line causes error
# print(s[0])  # ❌ TypeError


print("\n================= 3. UNIQUENESS RULE =================")
s = {1, 2, 2, 3, 3, 3}
print("Duplicates removed automatically:", s)

print("\nBoolean uniqueness trap:")
s = {True, 1}
print("{True, 1} =>", s)


print("\n================= 4. HASHABLE ELEMENTS ONLY =================")

print("Allowed elements:")
s = {1, 3.14, "python", (1, 2)}
print(s)

print("\nDisallowed elements (shown as comments):")
print("# {1, [2,3]}  -> TypeError")
print("# {1, {2:3}} -> TypeError")
print("# {1, {2,3}} -> TypeError")

print("\nTuple hashability edge case:")
print("# {(1, [2,3])} -> TypeError")


print("\n================= 5. MUTABLE CONTAINER =================")
s = {1, 2, 3}
print("Original:", s, "ID:", id(s))

s.add(4)
s.remove(2)
print("Modified:", s, "ID:", id(s))
print("Set is mutable, identity unchanged")


print("\n================= 6. SET CREATION METHODS =================")
s1 = {1, 2, 3}
s2 = set([1, 2, 3])
s3 = set("abc")
s4 = set()

print("Literal:", s1)
print("Constructor:", s2)
print("From string:", s3)
print("Empty set:", s4)

print("\nEmpty braces trap:")
d = {}
print("{} creates:", type(d))


print("\n================= 7. ADD / UPDATE / REMOVE =================")
s = {1, 2, 3}
print("Start:", s)

s.add(10)
print("After add(10):", s)

s.update([20, 30])
print("After update([20,30]):", s)

s.discard(99)
print("After discard(99):", s)

try:
    s.remove(99)
except KeyError:
    print("remove(99) -> KeyError")

removed = s.pop()
print("pop() removed:", removed)
print("Remaining:", s)

s.clear()
print("After clear():", s)


print("\n================= 8. MEMBERSHIP TESTING =================")
s = {1, 2, 3}
print("2 in set:", 2 in s)
print("5 in set:", 5 in s)


print("\n================= 9. SET OPERATIONS =================")
a = {1, 2, 3}
b = {3, 4, 5}

print("A:", a)
print("B:", b)

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference A-B:", a - b)
print("Symmetric Difference:", a ^ b)


print("\n================= 10. SUBSET & SUPERSET =================")
x = {1, 2}
y = {1, 2, 3}

print("x subset of y:", x.issubset(y))
print("y superset of x:", y.issuperset(x))
print("Proper subset (x < y):", x < y)


print("\n================= 11. SET COMPARISON =================")
print("{1,2} == {2,1}:", {1, 2} == {2, 1})
print("{1,2} == {1,2,3}:", {1, 2} == {1, 2, 3})


print("\n================= 12. FROZENSET =================")
fs = frozenset([1, 2, 3])
print("Frozen set:", fs)
print("Type:", type(fs))

print("\nUsing frozenset as dict key:")
d = {fs: "valid key"}
print(d)

print("\nFrozen set inside set:")
outer = {frozenset([1, 2]), frozenset([3, 4])}
print(outer)


print("\n================= 13. COMMON INTERVIEW TRAPS =================")
print("1) No indexing:", "# s[0] -> TypeError")
print("2) No slicing:", "# s[1:3] -> TypeError")
print("3) pop() is random")
print("4) {} is dict, not set")
print("5) Mutable elements not allowed")
print("6) Order is NOT insertion order")

print("\n================= END OF SET DEMO =================")
