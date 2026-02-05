"""
====================================================
PYTHON STRING – COMPLETE RULE DEMONSTRATION SCRIPT
====================================================
"""

print("\n==================== 1. STRING CREATION ====================")

s1 = "hello"
s2 = 'hello'
s3 = """hello"""
s4 = '''hello'''

print(type(s1), s1)
print(type(s2), s2)
print(type(s3), s3)
print(type(s4), s4)

empty = ""
print("Empty string length:", len(empty))


print("\n==================== 2. IMMUTABILITY ====================")

s = "python"
print("Original:", s, "| id:", id(s))

s2 = s.upper()
print("After upper():", s2, "| id:", id(s2))

print("Original unchanged:", s)

try:
    s[0] = "P"
except TypeError as e:
    print("Error when modifying string:", e)


print("\n==================== 3. INDEXING & SLICING ====================")

s = "python"

print("s[0]:", s[0])
print("s[-1]:", s[-1])
print("s[1:4]:", s[1:4])
print("s[:3]:", s[:3])
print("s[3:]:", s[3:])
print("Reverse:", s[::-1])


print("\n==================== 4. ITERATION ====================")

for ch in "abc":
    print("Char:", ch)


print("\n==================== 5. MEMBERSHIP ====================")

print("'py' in 'python':", "py" in "python")
print("'z' not in 'python':", "z" not in "python")


print("\n==================== 6. CONCATENATION ====================")

a = "hello"
b = "world"

c = a + " " + b
print("Concatenated:", c)

repeat = "ha" * 3
print("Repeated:", repeat)


print("\n==================== 7. CONCATENATION PERFORMANCE ====================")

parts = []
for i in range(5):
    parts.append(str(i))

joined = "".join(parts)
print("Joined efficiently:", joined)


print("\n==================== 8. STRING FORMATTING ====================")

name = "Vamsi"
age = 28

print("Old style: Name: %s, Age: %d" % (name, age))
print("format(): Name: {}, Age: {}".format(name, age))
print(f"f-string: Name: {name}, Age: {age}")
print(f"Expression inside f-string: {age + 1}")


print("\n==================== 9. ESCAPE & RAW STRINGS ====================")

print("New line:\nHello")
print("Tab:\tHello")
print("Quote: \"Hello\"")

path = r"C:\new\test.txt"
print("Raw string path:", path)


print("\n==================== 10. STRING METHODS ====================")

s = "  PyThOn ProGramMing  "

print("lower():", s.lower())
print("upper():", s.upper())
print("title():", s.title())
print("capitalize():", s.capitalize())
print("swapcase():", s.swapcase())

print("strip():", s.strip())
print("lstrip():", s.lstrip())
print("rstrip():", s.rstrip())

print("replace():", s.replace("PyThOn", "Java"))

print("find('Pro'):", s.find("Pro"))
try:
    print("index('Pro'):", s.index("Pro"))
except ValueError as e:
    print("index() error:", e)


print("\n==================== 11. SPLIT & JOIN ====================")

csv = "a,b,c,d"

parts = csv.split(",")
print("Split:", parts)

joined = "-".join(parts)
print("Joined:", joined)


print("\n==================== 12. CHECK METHODS ====================")

print("'abc'.isalpha():", "abc".isalpha())
print("'123'.isdigit():", "123".isdigit())
print("'abc123'.isalnum():", "abc123".isalnum())
print("'   '.isspace():", "   ".isspace())
print("'HELLO'.isupper():", "HELLO".isupper())
print("'hello'.islower():", "hello".islower())


print("\n==================== 13. VALUE vs IDENTITY ====================")

a = "hello"
b = "hello"

print("a == b:", a == b)
print("a is b:", a is b)

x = "".join(["py", "thon"])
y = "python"

print("x == y:", x == y)
print("x is y:", x is y)


print("\n==================== 14. STRING INTERNING ====================")

s1 = "hello_world"
s2 = "hello_world"

print("Interned strings s1 is s2:", s1 is s2)

s3 = "hello world"
s4 = "hello world"

print("Non-guaranteed interning s3 is s4:", s3 is s4)


print("\n==================== 15. HASHABILITY ====================")

data = {
    "name": "Vamsi",
    "role": "SDET"
}

print("Dictionary using strings:", data)
print("Hash of 'python':", hash("python"))


print("\n==================== 16. UNICODE & ENCODING ====================")

currency = "₹"
print("Unicode char:", currency)
print("Length:", len(currency))

encoded = currency.encode("utf-8")
print("Encoded bytes:", encoded)
print("Bytes length:", len(encoded))


print("\n==================== 17. COMMON PITFALLS ====================")

s = "hello"
s.replace("h", "H")
print("After replace (unchanged):", s)

print("\nAlways remember:")
print("✔ Strings are immutable")
print("✔ Use ==, not is")
print("✔ join() for performance")
print("✔ Strings are Unicode & hashable")

print("\n==================== END OF STRING DEMO ====================")
