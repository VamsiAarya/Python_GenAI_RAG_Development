words = ["level", "hello", "radar", "world", "madam"]

reversed_palindromes = [ word[::-1] for word in words if word==word[::-1]]

print(reversed_palindromes)