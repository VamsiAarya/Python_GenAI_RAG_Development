"""
PYTHON LISTS – COMPLETE DEMO SCRIPT
Covers:
- Identity, Type, Value
- Ordering
- Indexing & slicing
- Mutability
- append / extend / insert
- del / pop / remove
- Copying (shallow vs deep)
- Nested list reference trap
- Membership
- Sorting
- Time complexity intuition
"""

print("\n==============================")
print("1. WHAT IS A LIST?")
print("==============================")

lst = [10, "abc", 3.14, True]
print("List:", lst)
print("Type:", type(lst))
print("ID:", id(lst))

print("\n==============================")
print("2. IDENTITY vs VALUE (== vs is)")
print("==============================")

a = [1, 2, 3]
b = [1, 2, 3]

print("a == b:", a == b)   # value comparison
print("a is b:", a is b)   # identity comparison
print("id(a):", id(a))
print("id(b):", id(b))

print("\n==============================")
print("3. ORDER PRESERVATION")
print("==============================")

order_list = [10, 20, 30]
print("Order preserved:", order_list)
print("First element:", order_list[0])

print("\n==============================")
print("4. INDEXING (POSITIVE & NEGATIVE)")
print("==============================")

lst = [10, 20, 30, 40]
print("List:", lst)
print("lst[0]:", lst[0])
print("lst[-1]:", lst[-1])
print("lst[-2]:", lst[-2])

print("\n==============================")
print("5. SLICING RULES")
print("==============================")

lst = [0, 1, 2, 3, 4, 5]
print("Original:", lst)
print("lst[1:4]:", lst[1:4])
print("lst[:3]:", lst[:3])
print("lst[::2]:", lst[::2])
print("lst[::-1] (reverse):", lst[::-1])

print("\n==============================")
print("6. MUTABILITY")
print("==============================")

lst = [1, 2, 3]
print("Before:", lst, "ID:", id(lst))
lst[0] = 100
print("After:", lst, "ID:", id(lst))

print("\n==============================")
print("7. APPEND vs EXTEND vs INSERT")
print("==============================")

lst = [1, 2]
lst.append([3, 4])
print("After append:", lst)

lst = [1, 2]
lst.extend([3, 4])
print("After extend:", lst)

lst = [1, 2]
lst.insert(1, 99)
print("After insert:", lst)

print("\n==============================")
print("8. DELETION (del vs pop vs remove)")
print("==============================")

lst = [10, 20, 30, 40]
del lst[1]
print("After del index 1:", lst)

lst = [10, 20, 30, 40]
val = lst.pop()
print("pop():", val, "List:", lst)

lst = [10, 20, 30, 40]
lst.remove(30)
print("remove(30):", lst)

print("\n==============================")
print("9. LIST COPYING (REFERENCE TRAP)")
print("==============================")

a = [1, 2, 3]
b = a
b[0] = 999
print("a:", a)
print("b:", b)
print("Same object:", a is b)

print("\n--- Correct Copying ---")

a = [1, 2, 3]
b = a.copy()
b[0] = 999
print("a:", a)
print("b:", b)
print("Same object:", a is b)

print("\n==============================")
print("10. SHALLOW vs DEEP COPY")
print("==============================")

import copy

a = [[1, 2], [3, 4]]
b = a.copy()
b[0][0] = 999

print("Original (shallow issue):", a)
print("Copy:", b)

print("\n--- Deep Copy ---")

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0][0] = 999

print("Original:", a)
print("Deep Copy:", b)

print("\n==============================")
print("11. NESTED LIST MULTIPLICATION TRAP")
print("==============================")

lst = [[0]] * 3
print("Initial:", lst)

lst[0][0] = 99
print("After modification:", lst)

print("\n--- Correct Way ---")

lst = [[0] for _ in range(3)]
lst[0][0] = 99
print("Correct independent lists:", lst)

print("\n==============================")
print("12. MEMBERSHIP (in operator)")
print("==============================")

lst = [1, 2, 3, 4, 5]
print("5 in lst:", 5 in lst)
print("10 in lst:", 10 in lst)

print("\n==============================")
print("13. SORTING")
print("==============================")

lst = [5, 1, 4, 2, 3]
lst.sort()
print("Sorted in place:", lst)

lst = [5, 1, 4, 2, 3]
new_lst = sorted(lst)
print("Original:", lst)
print("Sorted copy:", new_lst)

print("\n--- Custom Sort ---")

words = ["apple", "kiwi", "banana"]
words.sort(key=len)
print("Sorted by length:", words)

print("\n==============================")
print("14. TIME COMPLEXITY INTUITION")
print("==============================")

print("""
Index access       -> O(1)
Append             -> O(1) amortized
Insert/Delete mid  -> O(n)
Membership (in)    -> O(n)
Pop last           -> O(1)
""")

print("\n==============================")
print("15. LIST vs TUPLE")
print("==============================")

lst = [1, 2, 3]
tpl = (1, 2, 3)

print("List:", lst, "Mutable:", True)
print("Tuple:", tpl, "Mutable:", False)

print("\n==============================")
print("END OF LIST DEMO")
print("==============================")
