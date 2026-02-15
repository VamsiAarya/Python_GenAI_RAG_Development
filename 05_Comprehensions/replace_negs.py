nums = [5, -2, 3, -1, 0]

no_negs = [ num if num>=0 else 0  for num in nums]

print(no_negs)