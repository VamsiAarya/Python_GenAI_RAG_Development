"""
OPERATOR OVERLOADING – COMPLETE BASIC DEMO
------------------------------------------

This script demonstrates:
1. Arithmetic operator overloading
2. Reverse operators
3. In-place operators
4. Comparison operators
5. len(), indexing
6. str() vs repr()
7. Truth value testing
"""

# ============================================================
# 1. ARITHMETIC OPERATOR OVERLOADING
# ============================================================

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


print("\n===== 1. Arithmetic Operators =====")
v1 = Vector(2, 3)
v2 = Vector(4, 5)

print("v1 + v2 =", v1 + v2)
print("v1 - v2 =", v1 - v2)
print("v1 * 3  =", v1 * 3)


# ============================================================
# 2. REVERSE OPERATOR (__radd__)
# ============================================================

class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other)

    def __radd__(self, other):
        return Number(other + self.value)

    def __repr__(self):
        return f"Number({self.value})"


print("\n===== 2. Reverse Operator =====")
n = Number(10)

print("n + 5  =", n + 5)
print("5 + n  =", 5 + n)


# ============================================================
# 3. IN-PLACE OPERATOR (__iadd__)
# ============================================================

class Counter:
    def __init__(self, count):
        self.count = count

    def __iadd__(self, other):
        self.count += other
        return self

    def __repr__(self):
        return f"Counter({self.count})"


print("\n===== 3. In-place Operator =====")
c = Counter(10)
print("Before += :", c)

c += 5
print("After  += :", c)


# ============================================================
# 4. COMPARISON OPERATOR OVERLOADING
# ============================================================

class Person:
    def __init__(self, age):
        self.age = age

    def __eq__(self, other):
        return self.age == other.age

    def __lt__(self, other):
        return self.age < other.age

    def __repr__(self):
        return f"Person(age={self.age})"


print("\n===== 4. Comparison Operators =====")
p1 = Person(30)
p2 = Person(40)

print("p1 == p2 :", p1 == p2)
print("p1 <  p2 :", p1 < p2)
print("p1 >  p2 :", p1 > p2)


# ============================================================
# 5. len() OPERATOR
# ============================================================

class Collection:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)


print("\n===== 5. len() Operator =====")
col = Collection([1, 2, 3, 4])
print("len(col) =", len(col))


# ============================================================
# 6. INDEXING OPERATOR
# ============================================================

class DataStore:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        return self.data[index]


print("\n===== 6. Indexing Operator =====")
store = DataStore(["a", "b", "c"])
print("store[0] =", store[0])
print("store[2] =", store[2])


# ============================================================
# 7. str() vs repr()
# ============================================================

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} costs ₹{self.price}"

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price})"


print("\n===== 7. str() vs repr() =====")
prod = Product("Laptop", 75000)

print("print(prod) :", prod)
print("repr(prod)  :", repr(prod))


# ============================================================
# 8. TRUTH VALUE TESTING
# ============================================================

class Box:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)


print("\n===== 8. Truth Value Testing =====")
box1 = Box([])
box2 = Box([1, 2, 3])

print("bool(box1) =", bool(box1))
print("bool(box2) =", bool(box2))


# ============================================================
# END OF SCRIPT
# ============================================================

print("\n===== END OF OPERATOR OVERLOADING BASICS =====")
