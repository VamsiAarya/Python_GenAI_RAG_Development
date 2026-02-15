matrix = [
    [1, 2, 3],
    [4, 5],
    [6]
]

nums = [ num for row in matrix for num in row]

print(nums)