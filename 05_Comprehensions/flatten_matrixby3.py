matrix = [
    [1, 3, 4],
    [6, 7, 9],
    [10, 12]
]

nums = [ num for row in matrix for num in row if num%3==0]

print(nums)