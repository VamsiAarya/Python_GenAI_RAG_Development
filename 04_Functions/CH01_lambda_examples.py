
# Lambda basics
add = lambda a, b: a + b
print(add(2, 3))

# Conditional lambda
even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print(even_odd(7))

# map
numbers = [1, 2, 3, 4]
squares = list(map(lambda x: x * x, numbers))
print(squares)

# filter
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)

# sorted
students = [("Alice", 85), ("Bob", 95), ("John", 90)]
print(sorted(students, key=lambda x: x[1]))

# closure
def multiplier(n):
    return lambda x: x * n

double = multiplier(2)
print(double(5))

# late binding fix
funcs = []
for i in range(3):
    funcs.append(lambda i=i: i)

print([f() for f in funcs])
