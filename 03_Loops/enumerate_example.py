"""
COMPLETE ENUMERATE() DEMONSTRATION SCRIPT
Author: For deep understanding & interviews

This script demonstrates:
1. What enumerate() is
2. Basic usage
3. enumerate vs range(len())
4. start parameter
5. enumerate with different iterables
6. Internal behavior
7. Real-world use cases
8. Common mistakes
9. When NOT to use enumerate()
"""

print("=" * 70)
print("1. BASIC ENUMERATE USAGE")
print("=" * 70)

data = ["apple", "banana", "cherry"]

for index, value in enumerate(data):
    print(index, value)


print("\n" + "=" * 70)
print("2. ENUMERATE RETURNS AN ITERATOR (LAZY EVALUATION)")
print("=" * 70)

e = enumerate(data)
print("Type:", type(e))
print("Converted to list:", list(e))


print("\n" + "=" * 70)
print("3. USING START PARAMETER")
print("=" * 70)

for index, value in enumerate(data, start=1):
    print(index, value)


print("\n" + "=" * 70)
print("4. ENUMERATE VS range(len())")
print("=" * 70)

print("❌ Using range(len())")
for i in range(len(data)):
    print(i, data[i])

print("\n✅ Using enumerate()")
for i, value in enumerate(data):
    print(i, value)


print("\n" + "=" * 70)
print("5. ENUMERATE WITH DIFFERENT ITERABLES")
print("=" * 70)

print("\n--- With STRING ---")
word = "python"
for i, ch in enumerate(word):
    print(i, ch)

print("\n--- With TUPLE ---")
t = (10, 20, 30)
for i, v in enumerate(t):
    print(i, v)

print("\n--- With SET (order not guaranteed) ---")
s = {"x", "y", "z"}
for i, v in enumerate(s):
    print(i, v)

print("\n--- With DICTIONARY (keys by default) ---")
d = {"a": 1, "b": 2, "c": 3}
for i, key in enumerate(d):
    print(i, key)

print("\n--- Dictionary VALUES ---")
for i, value in enumerate(d.values()):
    print(i, value)

print("\n--- Dictionary ITEMS (key-value pairs) ---")
for i, (k, v) in enumerate(d.items()):
    print(i, k, v)


print("\n" + "=" * 70)
print("6. REAL-WORLD USE CASES")
print("=" * 70)

print("\n--- Find index based on condition ---")
nums = [10, 25, 40, 55]
for i, n in enumerate(nums):
    if n > 30:
        print("First number > 30 at index:", i)
        break

print("\n--- Modify list elements using index ---")
nums = [1, 2, 3, 4]
for i, val in enumerate(nums):
    nums[i] = val * 10
print("Modified list:", nums)

print("\n--- Compare two lists position-wise ---")
a = ["ok", "fail", "ok"]
b = ["ok", "ok", "ok"]
for i, (x, y) in enumerate(zip(a, b)):
    if x != y:
        print("Mismatch at index:", i)

print("\n--- Logging / step numbering ---")
steps = ["login", "search", "checkout"]
for step_no, step in enumerate(steps, start=1):
    print(f"Step {step_no}: {step}")

print("\n--- Print elements at EVEN indexes ---")
values = [100, 200, 300, 400, 500]
for i, v in enumerate(values):
    if i % 2 == 0:
        print(v)


print("\n" + "=" * 70)
print("7. COMMON MISTAKES")
print("=" * 70)

print("\n❌ Not unpacking enumerate()")
for item in enumerate([1, 2, 3]):
    print(item)  # returns tuple (index, value)

print("\n❌ Modifying iterable structure while enumerating (DANGEROUS)")
lst = [1, 2, 3]
print("Original list:", lst)
for i, v in enumerate(lst):
    if v == 2:
        lst.append(99)  # modifying structure
    print("Current list:", lst)
# This can cause unexpected behavior


print("\n" + "=" * 70)
print("8. WHEN NOT TO USE ENUMERATE")
print("=" * 70)

print("When index is not needed:")
for value in data:
    print(value)


print("\n" + "=" * 70)
print("9. MENTAL MODEL OF ENUMERATE (SIMPLIFIED)")
print("=" * 70)

print("""
def enumerate(iterable, start=0):
    index = start
    for item in iterable:
        yield index, item
        index += 1
""")


print("\n" + "=" * 70)
print("END OF ENUMERATE() DEMONSTRATION")
print("=" * 70)
