
"""
===========================================================
PYTHON DICTIONARIES — COMPLETE RULES & BEHAVIOR DEMO SCRIPT
===========================================================

This script demonstrates:
1. What dictionaries are
2. Hash-table nature
3. Key immutability rule
4. Allowed vs disallowed keys
5. Key uniqueness (overwrite rule)
6. Values can be anything
7. Mutability of dictionaries
8. Insertion order preservation
9. O(1) lookup behavior (conceptual)
10. Hash collisions & equality
11. Iteration behavior
12. Dictionary views (dynamic)
13. Sorting behavior
14. Common real-world usage patterns

Run this file top-to-bottom.
"""

print("\n===== 1. BASIC DICTIONARY CREATION =====")

d = {
    "name": "Vamsi",
    "role": "SDET",
    "experience": 4
}
print(d)


# ---------------------------------------------------------

print("\n===== 2. DICTIONARY IS A KEY–VALUE MAPPING =====")
print("name ->", d["name"])
print("role ->", d["role"])


# ---------------------------------------------------------

print("\n===== 3. KEYS MUST BE HASHABLE (IMMUTABLE) =====")

print("Valid keys:")
valid_keys = [
    10,
    10.5,
    "string",
    True,
    (1, 2, 3),
    frozenset({1, 2, 3})
]

for k in valid_keys:
    print(f"{repr(k):>15} -> hashable =", isinstance(hash(k), int))

print("\nInvalid keys (will raise TypeError):")
invalid_keys = [
    [1, 2],
    {1, 2},
    {"a": 1}
]

for k in invalid_keys:
    try:
        hash(k)
    except TypeError as e:
        print(f"{repr(k):>15} -> {e}")



# ---------------------------------------------------------
print("\n===== BASIC INSERTION, ACCESS, UPDATE, DELETION =====")

# INSERTION
d = {}
print("\n-- Insertion --")
d["name"] = "Vamsi"
d["role"] = "SDET"
d["experience"] = 4
print("After insertions:", d)

# ACCESS
print("\n-- Access --")
print("name:", d["name"])
print("role (safe):", d.get("role"))
print("salary (default):", d.get("salary", "Not Available"))

# UPDATE
print("\n-- Update --")
d["experience"] = 5
print("After update:", d)

# BULK INSERT / UPDATE
print("\n-- Bulk update --")
d.update({"location": "India", "company": "Wipro"})
print(d)

# SETDEFAULT
print("\n-- setdefault --")
d.setdefault("projects", [])
print(d)

# DELETION USING del
print("\n-- Deletion using del --")
del d["company"]
print(d)

# DELETION USING pop
print("\n-- Deletion using pop --")
removed = d.pop("location")
print("Removed value:", removed)
print(d)

# popitem (LIFO)
print("\n-- popitem (last inserted) --")
last = d.popitem()
print("Removed:", last)
print(d)

# CLEAR ALL
print("\n-- clear --")
d.clear()
print(d)
# ---------------------------------------------------------

print("\n===== 4. WHY MUTABLE KEYS ARE DISALLOWED =====")

print("If keys could change, their hash would change and dict lookup would break.")
print("Hence: IMMUTABILITY = HASH STABILITY")


# ---------------------------------------------------------

print("\n===== 5. KEYS MUST BE UNIQUE =====")

d = {"a": 1, "a": 2, "a": 3}
print(d)
print("Last assignment wins because same key maps to same hash slot.")


# ---------------------------------------------------------

print("\n===== 6. VALUES CAN BE ANY OBJECT =====")

d = {
    "int": 10,
    "list": [1, 2, 3],
    "dict": {"x": 1},
    "tuple": (1, 2),
    "function": lambda x: x + 1,
    "object": object()
}
for k, v in d.items():
    print(f"{k:>10} -> {type(v)}")


# ---------------------------------------------------------

print("\n===== 7. DICTIONARIES ARE MUTABLE =====")

d = {"a": 1}
print("Original:", d)

d["b"] = 2
print("After adding b:", d)

d["a"] = 100
print("After modifying a:", d)

del d["b"]
print("After deleting b:", d)


# ---------------------------------------------------------

print("\n===== 8. INSERTION ORDER IS PRESERVED (PYTHON 3.7+) =====")

d = {}
d["first"] = 1
d["second"] = 2
d["third"] = 3

for k in d:
    print(k)


# ---------------------------------------------------------

print("\n===== 9. LOOKUP IS O(1) ON AVERAGE =====")

print("Dicts use hash tables, so lookup does not depend on size.")
print("d['key'] jumps directly to the memory location.")


# ---------------------------------------------------------

print("\n===== 10. HASH COLLISION DEMONSTRATION =====")

print("True == 1 :", True == 1)
print("hash(True) == hash(1):", hash(True) == hash(1))

d = {True: "yes", 1: "one"}
print("Dictionary content:", d)
print("Explanation: same hash + equality => overwrite")


# ---------------------------------------------------------

print("\n===== 11. COLLISION BUT NOT EQUAL =====")

class AlwaysSameHash:
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 42  # forced collision

    def __eq__(self, other):
        return self.value == other.value


a = AlwaysSameHash(1)
b = AlwaysSameHash(2)

print("hash(a):", hash(a))
print("hash(b):", hash(b))
print("a == b:", a == b)

d = {a: "A", b: "B"}
print("Dictionary with colliding keys:", d)
print("Python resolves collision using hash + equality check.")


# ---------------------------------------------------------

print("\n===== 12. ITERATING A DICT ITERATES OVER KEYS =====")

d = {"x": 1, "y": 2, "z": 3}

for key in d:
    print(key)


# ---------------------------------------------------------

print("\n===== 13. DICTIONARY VIEW OBJECTS ARE DYNAMIC =====")

d = {"a": 1}
keys_view = d.keys()

print("Before update:", list(keys_view))

d["b"] = 2
print("After update:", list(keys_view))


# ---------------------------------------------------------

print("\n===== 14. SORTING A DICTIONARY =====")

d = {"c": 3, "a": 1, "b": 2}

print("sorted(d):", sorted(d))
print("sorted(d.items()):", sorted(d.items()))

print("Note: sorting returns NEW lists, dict is unchanged.")


# ---------------------------------------------------------

print("\n===== 15. COMMON REAL-WORLD USE CASE =====")

user = {
    "id": 101,
    "name": "Vamsi",
    "skills": ["Java", "Python", "Selenium"],
    "active": True
}

for k, v in user.items():
    print(f"{k:>8} -> {v}")


# ---------------------------------------------------------

print("\n===== 16. SUMMARY =====")
print("""
• Keys must be immutable → hash stability
• Hashes are NOT unique → collisions are inevitable
• Python uses hash + equality to resolve collisions
• Dictionaries are mutable and insertion-ordered
• Lookup, insert, delete are O(1) on average
• Dicts are optimized for real-world data modeling
""")

print("===== END OF SCRIPT =====\n")
