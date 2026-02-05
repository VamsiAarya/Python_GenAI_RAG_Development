"""
=====================================================
 COMPLETE BYTEARRAY DEMO SCRIPT (ALL RULES + EDGE CASES)
=====================================================
"""

print("\n================= 1. CREATION =================")

# Empty bytearray
ba1 = bytearray()
print("Empty:", ba1)

# With size (zero-initialized)
ba2 = bytearray(5)
print("Size-based:", ba2)

# From bytes
ba3 = bytearray(b"ABC")
print("From bytes:", ba3)

# From list of ints (0-255 only)
ba4 = bytearray([65, 66, 67])
print("From int list:", ba4)

# From string (encoding mandatory)
ba5 = bytearray("hello", "utf-8")
print("From string:", ba5)


print("\n================= 2. INVALID CREATION =================")

try:
    bytearray([256])
except ValueError as e:
    print("ValueError (256):", e)

try:
    bytearray([-1])
except ValueError as e:
    print("ValueError (-1):", e)

try:
    bytearray("hello")
except TypeError as e:
    print("TypeError (missing encoding):", e)


print("\n================= 3. ELEMENT RULES =================")

ba = bytearray(b"A")
print("Initial:", ba)

# Valid assignment
ba[0] = 66
print("After valid assignment:", ba)

# Invalid assignment
try:
    ba[0] = 300
except ValueError as e:
    print("ValueError (out of range):", e)

try:
    ba[0] = "A"
except TypeError as e:
    print("TypeError (non-int):", e)


print("\n================= 4. INDEXING & SLICING =================")

ba = bytearray(b"ABCDE")

print("Original:", ba)
print("Index [0]:", ba[0])          # int
print("Slice [1:4]:", ba[1:4])      # bytearray

# Slice assignment (same length)
ba[1:3] = b"XY"
print("After slice replace:", ba)

# Slice assignment (different length)
ba[1:3] = b"LONG"
print("After resize via slice:", ba)


print("\n================= 5. NEGATIVE INDEXING =================")

ba = bytearray(b"XYZ")
ba[-1] = 65
print("Negative index assignment:", ba)


print("\n================= 6. MUTABILITY & REFERENCES =================")

a = bytearray(b"hi")
b = a        # reference copy

a[0] = 72
print("a:", a)
print("b (same object):", b)

# Proper copy
c = bytearray(a)
a[1] = 73
print("a after change:", a)
print("c (independent copy):", c)


print("\n================= 7. COMPARISON =================")

print("bytearray == bytearray:", bytearray(b"A") == bytearray(b"A"))
print("bytearray == bytes:", bytearray(b"A") == b"A")
print("bytearray is bytearray:", bytearray(b"A") is bytearray(b"A"))


print("\n================= 8. COMMON METHODS =================")

ba = bytearray(b"ABC")
ba.append(68)
print("append:", ba)

ba.extend([69, 70])
print("extend:", ba)

ba.insert(0, 64)
print("insert:", ba)

ba.remove(65)
print("remove:", ba)

removed = ba.pop()
print("pop:", removed, ba)

ba.reverse()
print("reverse:", ba)

print("hex:", ba.hex())

ba.clear()
print("clear:", ba)


print("\n================= 9. BOOLEAN EDGE CASE =================")

# bool is subclass of int
ba = bytearray([True, False, True])
print("Booleans stored as bytes:", ba)
print("Actual values:", list(ba))


print("\n================= 10. MEMORYVIEW SHARED MEMORY =================")

ba = bytearray(b"ABC")
mv = memoryview(ba)

mv[0] = 97
print("bytearray after memoryview change:", ba)
print("memoryview:", mv.tolist())


print("\n================= 11. ENCODING & DECODING =================")

ba = bytearray("नमस्ते", "utf-8")
print("UTF-8 bytearray:", ba)
print("Decoded back:", ba.decode("utf-8"))

try:
    bytearray("नमस्ते", "ascii")
except UnicodeEncodeError as e:
    print("UnicodeEncodeError:", e)


print("\n================= 12. BYTEARRAY VS BYTES =================")

b = b"ABC"
try:
    b[0] = 65
except TypeError as e:
    print("bytes immutability:", e)

ba = bytearray(b"ABC")
ba[0] = 65
print("bytearray mutability:", ba)


print("\n================= 13. ITERATION =================")

ba = bytearray(b"ABC")
for i, v in enumerate(ba):
    print(f"Index {i} -> value {v}")


print("\n================= 14. MEMBERSHIP =================")

print("65 in ba:", 65 in ba)
print("b'A' in ba:", b"A" in ba)   # checks subsequence


print("\n================= 15. EMPTY & TRUTHINESS =================")

empty = bytearray()
print("Empty:", empty)
print("bool(empty):", bool(empty))

non_empty = bytearray(b"\x00")
print("Non-empty:", non_empty)
print("bool(non_empty):", bool(non_empty))


print("\n================= DEMO COMPLETE =================")
