"""
=========================================================
PYTHON BOOLEAN (bool) – COMPLETE UNDERSTANDING WITH EXAMPLES
=========================================================

Key concepts covered:
1. What is a boolean
2. bool is a subclass of int
3. Everything is an object
4. Identity, Type, Value
5. Immutability of booleans
6. Singleton nature of True and False
7. == vs is for booleans
8. Truthy and Falsy values
9. Boolean operations
10. Type conversion to bool
11. Common pitfalls
"""

print("\n===== 1. WHAT IS A BOOLEAN =====")

# Boolean represents logical truth values
a = True
b = False

print(a, b)
print(type(a), type(b))


print("\n===== 2. BOOL IS A SUBCLASS OF INT =====")

"""
In Python:
bool -> int -> object

True  behaves like 1
False behaves like 0
"""

print(isinstance(True, int))
print(isinstance(False, int))

print("True == 1:", True == 1)
print("False == 0:", False == 0)

print("True + True:", True + True)     # 1 + 1 = 2
print("True * 10:", True * 10)         # 1 * 10 = 10


print("\n===== 3. EVERYTHING IS AN OBJECT =====")

x = True

print("Value:", x)
print("Type:", type(x))
print("Identity:", id(x))


print("\n===== 4. IDENTITY, TYPE, VALUE =====")

p = True
q = True

print("p value:", p)
print("q value:", q)

print("p id:", id(p))
print("q id:", id(q))

print("p is q:", p is q)   # Always True
print("p == q:", p == q)


print("\n===== 5. SINGLETON NATURE OF BOOLEANS =====")

"""
True and False are SINGLETONS.
There is exactly ONE True and ONE False object in Python.
"""

x = True
y = False
z = True

print(x is z)      # True
print(x is y)      # False


print("\n===== 6. IMMUTABILITY OF BOOLEANS =====")

"""
Booleans are IMMUTABLE.
You cannot change True into False.
A new reference is created instead.
"""

flag = True
print("Before:", flag, "id:", id(flag))

flag = False

print("After :", flag, "id:", id(flag))


print("\n===== 7. == vs is FOR BOOLEANS =====")

"""
For booleans:
- == compares value
- is compares identity

Since True and False are singletons,
'is' is SAFE for booleans.
"""

a = True
b = True

print("a == b:", a == b)
print("a is b:", a is b)

a = False
b = False

print("a == b:", a == b)
print("a is b:", a is b)


print("\n===== 8. BOOLEAN OPERATORS =====")

x = True
y = False

print("x and y:", x and y)
print("x or y :", x or y)
print("not x  :", not x)


print("\n===== 9. TRUTHY AND FALSY VALUES =====")

"""
Any object can be evaluated as True or False.
This is called truthiness.
"""

values = [
    0, 1, -1,
    "", "hello",
    [], [1, 2],
    {}, {"a": 1},
    None
]

for v in values:
    print(f"{repr(v):>12} -> bool(v) = {bool(v)}")


print("\n===== 10. TYPE CONVERSION TO BOOL =====")

print(bool(0))        # False
print(bool(1))        # True
print(bool(100))      # True

print(bool(""))       # False
print(bool(" "))      # True (non-empty string)

print(bool([]))       # False
print(bool([0]))      # True

print(bool(None))     # False


print("\n===== 11. COMMON PITFALLS =====")

"""
Pitfall 1: Using == True instead of direct check
"""

flag = True

# BAD
if flag == True:
    print("Bad style")

# GOOD
if flag:
    print("Good style")


print("\nPitfall 2: Confusing bool with int")

print("True == 1:", True == 1)
print("True is 1:", True is 1)   # Always False


print("\nPitfall 3: Using `is` for non-boolean values")

x = 1
if x is True:
    print("WRONG")   # never do this


print("\n===== SUMMARY =====")
print("""
✔ bool is a subclass of int
✔ True == 1 and False == 0 (value-wise)
✔ True and False are SINGLETONS
✔ Booleans are immutable
✔ 'is' is SAFE only for True/False/None
✔ Truthiness is widely used in Python
""")
