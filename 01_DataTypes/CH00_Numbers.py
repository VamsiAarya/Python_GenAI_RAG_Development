"""
=========================================================
PYTHON INTEGER (int) – COMPLETE UNDERSTANDING WITH EXAMPLES
=========================================================

Key concepts covered:
1. What is an integer in Python
2. Everything is an object
3. Identity, Type, Value
4. How integers are created
5. Immutability of integers
6. Memory behavior & object reuse (interning)
7. Integer operations
8. Type conversion
9. Comparison & identity checks
10. Common pitfalls
"""

print("\n===== 1. WHAT IS AN INTEGER IN PYTHON =====")

# Integer represents whole numbers (positive, negative, or zero)
a = 10
b = -25
c = 0

print(a, b, c)
print(type(a))  # <class 'int'>


print("\n===== 2. EVERYTHING IS AN OBJECT =====")

# In Python, integers are objects
x = 100

# id() gives the memory identity of the object
print("Value:", x)
print("Type:", type(x))
print("Identity (memory address):", id(x))


print("\n===== 3. IDENTITY, TYPE, VALUE =====")

"""
Identity → where the object lives in memory (id)
Type     → what kind of object it is (int)
Value    → the data the object holds
"""

p = 50
q = 50

print("p value:", p)
print("q value:", q)

print("p id:", id(p))
print("q id:", id(q))
print("p is q:", p is q)   # identity comparison
print("p == q:", p == q)   # value comparison


print("\n===== 4. INTEGER INTERNING (IMPORTANT) =====")

"""
This is applicable only of CPython
Python internally caches small integers (usually -5 to 256).
So variables pointing to same small integer share memory.
"""

i1 = 200
i2 = 200

print("i1 id:", id(i1))
print("i2 id:", id(i2))
print("i1 is i2:", i1 is i2)  # True (cached)


# Large integers are NOT guaranteed to be cached
j1 = 1000000
j2 = 1000000

print("j1 id:", id(j1))
print("j2 id:", id(j2))
print("j1 is j2:", j1 is j2)  # Often False


print("\n===== 5. IMMUTABILITY OF INTEGERS =====")

"""
Integers are IMMUTABLE.
You cannot change the value of an existing integer object.
Instead, Python creates a NEW object.
"""

num = 10
print("Before:")
print("num =", num, "id =", id(num))

num = num + 1   # new object is created

print("After:")
print("num =", num, "id =", id(num))


print("\n===== 6. WHY MUTABILITY IS ABOUT IDENTITY =====")

"""
Mutability is NOT about value change.
It is about whether identity (id) changes or not.
"""

a = 5
print("a =", a, "id =", id(a))

a = a * 2
print("a =", a, "id =", id(a))  # different id → immutable


print("\n===== 7. INTEGER OPERATIONS =====")

x = 15
y = 4

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division (float):", x / y)
print("Floor Division:", x // y)
print("Modulus:", x % y)
print("Power:", x ** y)


print("\n===== 8. COMPARISON OPERATORS =====")

a = 10
b = 20

print("a == b:", a == b)
print("a != b:", a != b)
print("a < b:", a < b)
print("a > b:", a > b)
print("a <= b:", a <= b)
print("a >= b:", a >= b)


print("\n===== 9. VALUE vs IDENTITY (== vs is) =====")

m = 256
n = 256

print("m == n:", m == n)   # compares value
print("m is n:", m is n)   # compares identity

m = 257
n = 257

print("m == n:", m == n)
print("m is n:", m is n)


print("\n===== 10. TYPE CONVERSION TO INT =====")

# From string
s = "123"
num = int(s)
print(num, type(num))

# From float (decimal part is removed, NOT rounded)
f = 9.99
print(int(f))


print("\n===== 11. INTEGER SIZE (NO LIMIT) =====")

"""
Python integers have NO fixed size limit.
They grow as much as memory allows.
"""

big_num = 10 ** 100
print(big_num)
print("Digits:", len(str(big_num)))


print("\n===== 12. COMMON PITFALL =====")

"""
Never use `is` for value comparison.
Use `==`.
"""

a = 1000
b = 1000

print("a == b:", a == b)   # correct
print("a is b:", a is b)   # unreliable


print("\n===== SUMMARY =====")
print("""
✔ Integers are objects
✔ Identified by id, type, value
✔ Integers are immutable
✔ Changing value creates new object
✔ Small integers are cached
✔ Use == for value, is for identity
""")
